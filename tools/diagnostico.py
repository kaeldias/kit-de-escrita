"""Confere se o kit está pronto para uso e mostra o que falta.

Checks whether the kit is ready and shows what is missing. Rode a partir de
qualquer Python 3: python tools/diagnostico.py. Cole o resumo final ao abrir
uma issue. Não altera nenhum arquivo.
"""
import argparse
import os
import platform
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
INSTALADOR = "install.ps1" if os.name == "nt" else "install.sh"
SKILLS = ["kit-writing-coach", "humanizer", "obsidian-markdown"]


def main():
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    itens = []
    versao = sys.version.split()[0]
    itens.append(("Python 3.10+", sys.version_info >= (3, 10), versao,
                  "Instale o Python 3.10 ou mais novo e rode o instalador de novo. / Install Python 3.10+ and rerun the installer."))
    faltando = [f"{pasta}/skills/{nome}" for pasta in [".agents", ".claude", ".github"] for nome in SKILLS
                if not (RAIZ / pasta / "skills" / nome / "SKILL.md").is_file()]
    itens.append(("Skills para assistentes", not faltando,
                  "registradas / registered" if not faltando else f"{len(faltando)} ausente(s) / missing",
                  f"Rode {INSTALADOR} na pasta do kit. / Run {INSTALADOR} in the kit folder."))
    projeto = RAIZ / "projeto-inicial"
    arquivos = ["briefing.md", "rascunho.md", "CONTINUAR.md"]
    faltam = [a for a in arquivos if not (projeto / a).is_file()]
    itens.append(("Projeto inicial", not faltam, "projeto-inicial" if not faltam else "faltam / missing: " + ", ".join(faltam),
                  f"Rode {INSTALADOR} ou python tools/start_project.py. / Run {INSTALADOR} or python tools/start_project.py."))
    exemplo = subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "estimar_duracao.py"), str(RAIZ / "examples" / "speech.txt")],
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
    itens.append(("Ferramenta de duração", exemplo.returncode == 0 and "Palavras: 45" in exemplo.stdout,
                  "exemplo conferido / example checked" if exemplo.returncode == 0 else (exemplo.stderr.strip() or "falhou / failed"),
                  "Baixe o kit de novo pelo ZIP; algum arquivo pode estar faltando. / Download the ZIP again; a file may be missing."))

    for nome, ok, detalhe, conserto in itens:
        print(f"[{'ok' if ok else 'FALTA'}] {nome}: {detalhe}")
        if not ok:
            print(f"       {conserto}")
    pendentes = sum(1 for item in itens if not item[1])
    print()
    print("Tudo pronto. / Everything is ready." if not pendentes else f"{pendentes} item(ns) para resolver. / {pendentes} item(s) to fix.")
    print()
    print("Resumo para issues / Summary for issues:")
    print(f"  sistema / system: {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"  python: {versao}")
    return 1 if pendentes else 0


if __name__ == "__main__":
    sys.exit(main())
