"""Aponta vícios comuns de texto gerado por IA, sem alterar o arquivo.

Confere expressões genéricas, a fórmula "não apenas... mas também",
travessões, frases longas e palavras repetidas no mesmo parágrafo, e
estima o tempo de fala. Os apontamentos são sugestões: quem decide é
quem escreve.
"""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import sys

# Mesma regra de contagem de estimar_duracao.py.
PALAVRA = re.compile(r"\b\w+(?:['’-]\w+)*\b", re.UNICODE)

EXPRESSOES = {
    "pt": [
        "vale ressaltar", "vale destacar", "é importante ressaltar", "é importante destacar",
        "é importante notar", "cabe ressaltar", "convém ressaltar", "é crucial",
        "é fundamental destacar", "no cenário atual", "no mundo atual", "nos dias de hoje",
        "no mundo de hoje", "neste contexto", "nesse contexto", "em um mundo cada vez mais",
        "mergulhar", "mergulha", "mergulhe", "mergulhemos", "mergulhando", "desvendar", "desvende", "tapeçaria",
        "testemunho de", "papel fundamental", "papel crucial", "desempenha um papel",
        "desempenha papel", "potencializar", "alavancar", "impulsionar", "robusto", "robusta",
        "vibrante", "meticuloso", "meticulosa", "intrincado", "intrincada", "jornada de",
        "em suma", "em resumo", "em conclusão", "em última análise", "sem sombra de dúvidas",
        "revolucionário", "revolucionária", "divisor de águas", "deixa um impacto duradouro",
        "liberar o potencial", "libere o potencial", "explorar o potencial",
    ],
    "en": [
        "delve", "delves", "delving", "tapestry", "testament to", "it is worth noting",
        "it's worth noting", "it is important to note", "in today's fast-paced world",
        "in today's world", "in the ever-evolving", "unlock the potential", "unlock the power",
        "navigate the complexities", "pivotal", "vibrant", "meticulous", "meticulously",
        "intricate", "in conclusion", "in summary", "furthermore", "moreover", "game-changer",
        "game changer", "seamless", "seamlessly", "leverage", "robust", "plays a crucial role",
        "plays a vital role", "a rich tapestry", "embark on a journey",
    ],
}

FORMULA = {
    "pt": re.compile(r"\bnão\s+(?:apenas|só|somente)\b[^.!?…]*?\b(?:mas|como)\s+(?:também|sim)\b", re.I),
    "en": re.compile(r"\bnot\s+(?:only|just|merely)\b[^.!?…]*?\bbut(?:\s+also)?\b", re.I),
}

TRAVESSAO = re.compile(r"[—–]")
FIM_DE_FRASE = re.compile(r"[.!?…]+[\"'”’)\]*_]*(?=\s|$)")
PARAGRAFO = re.compile(r"(?:^[ \t]*\S.*(?:\n|$))+", re.M)
INICIO_DE_LISTA = re.compile(r"^\s*(?:#{1,6}\s|[-*+]\s|\d+[.)]\s|>)", re.M)
PALAVRA_LONGA = re.compile(r"[^\W\d_]{6,}")
# Trechos de Markdown que não são texto corrido: blocos e trechos de código,
# endereços de links e imagens, endereços soltos e comentários HTML.
NAO_E_TEXTO = re.compile(
    r"^```.*?^```|`[^`\n]*`|(?<=\])\([^)\s]*(?:\s+\"[^\"]*\")?\)|https?://\S+|<!--.*?-->",
    re.S | re.M,
)


def positivo(valor, nome="o valor"):
    numero = float(valor)
    if not math.isfinite(numero) or numero <= 0:
        raise argparse.ArgumentTypeError(f"{nome} deve ser positivo e finito")
    return numero


def inteiro_positivo(valor):
    numero = int(valor)
    if numero <= 0:
        raise argparse.ArgumentTypeError("o limite deve ser um inteiro positivo")
    return numero


def contar_palavras(texto):
    return len(PALAVRA.findall(texto))


def linha_de(texto, posicao):
    return texto.count("\n", 0, posicao) + 1


def trecho(texto, limite=70):
    texto = " ".join(texto.split())
    return texto if len(texto) <= limite else texto[: limite - 1].rstrip() + "…"


def limpar(texto):
    """Apaga o que não é texto corrido, mantendo posições e quebras de linha."""
    return NAO_E_TEXTO.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), texto)


def frases(paragrafo, inicio):
    """Divide um parágrafo em frases, com a posição de cada uma no texto."""
    cortes = [m.end() for m in FIM_DE_FRASE.finditer(paragrafo)]
    # Itens de lista e títulos começam frase nova mesmo sem ponto antes.
    cortes += [m.start() for m in INICIO_DE_LISTA.finditer(paragrafo) if m.start() > 0]
    anterior = 0
    for corte in sorted(set(cortes)) + [len(paragrafo)]:
        pedaco = paragrafo[anterior:corte]
        if pedaco.strip():
            deslocamento = len(pedaco) - len(pedaco.lstrip())
            yield inicio + anterior + deslocamento, pedaco.strip()
        anterior = corte


def revisar(texto, idioma="pt", frase_max=30, repeticoes=3):
    """Devolve a lista de apontamentos, cada um com linha, tipo, mensagem e trecho."""
    achados = []
    texto = limpar(texto)

    def apontar(posicao, tipo, mensagem, encontrado):
        achados.append({
            "linha": linha_de(texto, posicao),
            "tipo": tipo,
            "mensagem": mensagem,
            "trecho": trecho(encontrado),
        })

    for expressao in EXPRESSOES[idioma]:
        padrao = re.compile(r"(?<!\w)" + re.escape(expressao).replace(r"\ ", r"\s+") + r"(?!\w)", re.I)
        for m in padrao.finditer(texto):
            apontar(m.start(), "expressao", "expressão genérica; diga a coisa concreta", m.group())

    for m in FORMULA[idioma].finditer(texto):
        apontar(m.start(), "formula", "fórmula de contraste; afirme direto", m.group())

    for m in TRAVESSAO.finditer(texto):
        inicio = texto.rfind("\n", 0, m.start()) + 1
        fim = texto.find("\n", m.end())
        apontar(m.start(), "travessao", "travessão; troque por vírgula, ponto ou parênteses",
                texto[inicio: fim if fim != -1 else len(texto)])

    for bloco in PARAGRAFO.finditer(texto):
        paragrafo = bloco.group()
        for posicao, frase in frases(paragrafo, bloco.start()):
            total = contar_palavras(frase)
            if total > frase_max:
                apontar(posicao, "frase_longa", f"frase com {total} palavras (limite {frase_max})", frase)
        contagem = Counter(p.lower() for p in PALAVRA_LONGA.findall(paragrafo))
        for palavra, vezes in sorted(contagem.items()):
            if vezes >= repeticoes:
                primeira = re.search(rf"(?<!\w){re.escape(palavra)}(?!\w)", paragrafo, re.I)
                apontar(bloco.start() + primeira.start(), "repeticao",
                        f"“{palavra}” aparece {vezes} vezes no parágrafo", palavra)

    achados.sort(key=lambda a: (a["linha"], a["tipo"]))
    return achados


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("arquivo", help="arquivo de texto UTF-8, ou - para ler da entrada padrão")
    parser.add_argument("--idioma", choices=sorted(EXPRESSOES), default="pt",
                        help="lista de expressões e fórmula a conferir (padrão: pt)")
    parser.add_argument("--frase-max", type=inteiro_positivo, default=30,
                        help="palavras a partir das quais a frase é apontada como longa (padrão: 30)")
    parser.add_argument("--palavras-por-minuto", type=lambda v: positivo(v, "a velocidade"), default=140,
                        help="velocidade de fala para a estimativa (padrão: 140)")
    parser.add_argument("--json", action="store_true", help="imprime o resultado em JSON")
    parser.add_argument("--estrito", action="store_true",
                        help="sai com código 1 se houver apontamentos (útil em verificações automáticas)")
    args = parser.parse_args(argv)

    try:
        if args.arquivo == "-":
            texto = sys.stdin.read()
        else:
            texto = Path(args.arquivo).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as erro:
        parser.error(f"não foi possível ler o arquivo: {erro}")

    achados = revisar(texto, args.idioma, args.frase_max)
    palavras = contar_palavras(limpar(texto))
    segundos = round(palavras / args.palavras_por_minuto * 60)
    minutos, resto = divmod(segundos, 60)

    if args.json:
        print(json.dumps({
            "palavras": palavras,
            "duracao_segundos": segundos,
            "apontamentos": achados,
        }, ensure_ascii=False, indent=2))
    else:
        for a in achados:
            print(f"linha {a['linha']}: {a['mensagem']}: {a['trecho']}")
        print(f"Palavras: {palavras}")
        print(f"Duração estimada: {minutos} min {resto:02d} s")
        print(f"Apontamentos: {len(achados)}" if achados else "Nenhum apontamento.")
        print("Os apontamentos são sugestões; o texto não foi alterado.")
    return 1 if args.estrito and achados else 0


if __name__ == "__main__":
    sys.exit(main())
