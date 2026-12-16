"""Quebra um roteiro em cenas, elementos e lista de planos.

Formato aceito (texto simples ou Fountain, .txt ou .md):
- Cena: linha que começa com INT. ou EXT. (ex.: INT. CASA - DIA).
- Personagem: linha em MAIÚSCULAS, seguida da fala.
- Fala: linhas após o personagem, até uma linha vazia.
- Ação: as demais linhas.
- Transição: linha terminada em TO: ou CORTE PARA:.

A lista de planos é uma sugestão para ajustar na gravação: plano geral
para abrir a cena, plano médio para cada fala e plano de ação para cada
trecho de ação. Nunca sobrescreve uma saída existente.
"""
import argparse
import json
import re
from pathlib import Path


CENA = re.compile(r"^(INT\.?|EXT\.?|INT\s*/\s*EXT\.?)\b", re.IGNORECASE)


def e_personagem(linha):
    if len(linha) > 40 or not any(c.isalpha() for c in linha):
        return False
    if linha != linha.upper():
        return False
    if linha[-1] in ".,;:!?":
        return False
    return True


def nome_personagem(linha):
    nome = re.sub(r"\s*\(.*\)\s*$", "", linha).strip()
    return nome or linha


def analisar(linhas):
    cenas = []
    cena = None
    fala = None

    def fechar_fala():
        nonlocal fala
        if fala and fala["texto"].strip():
            cena["falas"].append({"personagem": fala["personagem"],
                                  "texto": " ".join(fala["texto"].split())})
        fala = None

    def fechar_cena():
        nonlocal cena
        if cena is None:
            return
        fechar_fala()
        cenas.append(cena)
        cena = None

    for linha in linhas:
        texto = linha.strip()
        if not texto:
            fechar_fala()
            continue
        if CENA.match(texto):
            fechar_cena()
            resto = CENA.sub("", texto, count=1).strip(" .")
            partes = [p.strip() for p in resto.split(" - ")]
            local = partes[0] if partes else ""
            periodo = partes[-1] if len(partes) > 1 else ""
            cena = {"numero": len(cenas) + 1, "cabecalho": texto.upper(),
                    "local": local, "periodo": periodo,
                    "personagens": [], "falas": [], "acao": [], "planos": []}
            continue
        if cena is None:
            continue
        if texto.upper().endswith(("TO:", "CORTE PARA:")):
            fechar_fala()
            continue
        if e_personagem(texto):
            fechar_fala()
            nome = nome_personagem(texto)
            if nome not in cena["personagens"]:
                cena["personagens"].append(nome)
            fala = {"personagem": nome, "texto": ""}
            continue
        if fala is not None:
            fala["texto"] += (" " if fala["texto"] else "") + texto
        else:
            cena["acao"].append(texto)
    fechar_cena()
    for cena in cenas:
        cena["planos"] = montar_planos(cena)
    return cenas


def montar_planos(cena):
    planos = []
    if cena["local"]:
        planos.append(f"Plano geral — {cena['local']}")
    for item in cena["acao"]:
        palavras = item.split()
        resumo = " ".join(palavras[:6]) + ("…" if len(palavras) > 6 else "")
        planos.append(f"Plano de ação — {resumo}")
    for fala in cena["falas"]:
        planos.append(f"Plano médio — {fala['personagem']}")
    return planos


def para_markdown(resultado):
    partes = [f"# {resultado['titulo']}", "",
              f"Cenas: {resultado['total_cenas']}",
              f"Personagens: {', '.join(resultado['personagens']) or 'nenhum'}", ""]
    for cena in resultado["cenas"]:
        partes.append(f"## Cena {cena['numero']} — {cena['cabecalho']}")
        partes.append("")
        partes.append(f"Local: {cena['local'] or 'não informado'}")
        partes.append(f"Período: {cena['periodo'] or 'não informado'}")
        partes.append(f"Personagens: {', '.join(cena['personagens']) or 'nenhum'}")
        partes.append("")
        if cena["falas"]:
            partes.append("### Falas")
            partes.append("")
            for fala in cena["falas"]:
                partes.append(f"- **{fala['personagem']}:** {fala['texto']}")
            partes.append("")
        if cena["acao"]:
            partes.append("### Ação")
            partes.append("")
            for item in cena["acao"]:
                partes.append(f"- {item}")
            partes.append("")
        partes.append("### Lista de planos")
        partes.append("")
        for plano in cena["planos"]:
            partes.append(f"- {plano}")
        partes.append("")
    return "\n".join(partes)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("roteiro", type=Path, help="roteiro em texto simples ou Fountain")
    ap.add_argument("--saida", type=Path, default=None,
                    help="arquivo de saída (padrão: imprime na tela)")
    ap.add_argument("--formato", choices=["json", "md"], default="json",
                    help="formato da saída (padrão: json)")
    a = ap.parse_args()
    if not a.roteiro.is_file():
        ap.error("O roteiro precisa existir.")
    if a.saida is not None and a.saida.exists():
        ap.error("Escolha uma saída que ainda não exista.")
    try:
        texto = a.roteiro.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as e:
        ap.error(f"Não foi possível ler o roteiro: {e}")
    cenas = analisar(texto.splitlines())
    if not cenas:
        ap.error("Nenhuma cena encontrada. Verifique o formato: cenas começam com INT. ou EXT.")
    personagens = []
    for cena in cenas:
        for nome in cena["personagens"]:
            if nome not in personagens:
                personagens.append(nome)
    resultado = {"titulo": a.roteiro.stem, "total_cenas": len(cenas),
                 "personagens": personagens, "cenas": cenas}
    conteudo = para_markdown(resultado) if a.formato == "md" else json.dumps(
        resultado, ensure_ascii=False, indent=2)
    if a.saida is None:
        print(conteudo)
    else:
        a.saida.parent.mkdir(parents=True, exist_ok=True)
        with a.saida.open("x", encoding="utf-8") as arquivo:
            arquivo.write(conteudo + "\n")
        print(f"Quebra gravada em {a.saida}: {len(cenas)} cenas, "
              f"{len(personagens)} personagens. Revise os planos antes de gravar.")


if __name__ == "__main__":
    main()
