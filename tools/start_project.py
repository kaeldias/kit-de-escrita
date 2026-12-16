# Prepare a private starter project without replacing existing files.
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DESTINATION = ROOT / "projeto-inicial"
FILES = {
    "briefing.md": (ROOT / "modelos" / "briefing.md").read_text(encoding="utf-8") + "\n---\n\n" + (ROOT / "models" / "brief.md").read_text(encoding="utf-8"),
    "rascunho.md": "# Rascunho / Draft\n\nEscreva sua primeira ideia aqui. / Write your first idea here.\n",
    "CONTINUAR.md": (ROOT / "modelos" / "continuidade.md").read_text(encoding="utf-8") + "\n---\n\n" + (ROOT / "models" / "continuity.md").read_text(encoding="utf-8"),
}

argparse.ArgumentParser(
    description="Cria projeto-inicial com briefing, rascunho e CONTINUAR.md, sem substituir arquivos existentes. "
    "Creates projeto-inicial with a brief, a draft and CONTINUAR.md without replacing existing files."
).parse_args()

DESTINATION.mkdir(exist_ok=True)
for name, content in FILES.items():
    try:
        with (DESTINATION / name).open("x", encoding="utf-8", newline="\n") as output:
            output.write(content)
    except FileExistsError:
        print(f"Preservado / Preserved: {name}")
    else:
        print(f"Criado / Created: {name}")
print("Comece por / Start with: projeto-inicial/briefing.md")
