"""Compare elementos literais em dois textos UTF-8, sem alterar os arquivos.

O resultado é uma triagem. Números por extenso, paráfrases e referências
em formatos incomuns podem não ser reconhecidos. Também não avalia o
significado, a fidelidade teológica ou a precisão das citações e fontes.
"""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unicodedata


BOOKS = (
    "Gênesis|Êxodo|Levítico|Números|Deuteronômio|Josué|Juízes|Rute|"
    "Samuel|Reis|Crônicas|Esdras|Neemias|Ester|Jó|Salmos?|Provérbios|"
    "Eclesiastes|Cânticos|Isaías|Jeremias|Lamentações|Ezequiel|Daniel|"
    "Oséias|Oseias|Joel|Amós|Obadias|Jonas|Miqueias|Naum|Habacuque|"
    "Sofonias|Ageu|Zacarias|Malaquias|Mateus|Marcos|Lucas|João|Atos|"
    "Romanos|Coríntios|Gálatas|Efésios|Filipenses|Colossenses|"
    "Tessalonicenses|Timóteo|Tito|Filemom|Hebreus|Tiago|Pedro|Judas|"
    "Apocalipse"
)
NUMBER = re.compile(r"(?<!\w)\d+(?:[.,]\d+)*(?!\w)", re.UNICODE)
ACCENT_VARIANTS = {
    "á": "[aáàâãä]", "â": "[aáàâãä]", "ã": "[aáàâãä]",
    "é": "[eéèêë]", "ê": "[eéèêë]", "í": "[iíìîï]",
    "ó": "[oóòôõö]", "ô": "[oóòôõö]", "ú": "[uúùûü]",
    "ç": "[cç]",
}
BOOK_PATTERN = "".join(ACCENT_VARIANTS.get(char.lower(), char) for char in BOOKS)
REFERENCE = re.compile(
    rf"(?<!\w)(?:[1-3]\s+)?(?:{BOOK_PATTERN})\s+\d+\s*[.:]\s*\d+"
    r"(?:\s*[-–]\s*\d+)?(?!\w)", re.IGNORECASE
)
QUOTES = re.compile(r'“([^”\n]+)”|«([^»\n]+)»|"([^"\n]+)"')


def reference_key(value):
    """Ignore diferenças de caixa, acento e pontuação de referência."""
    value = unicodedata.normalize("NFKD", value.casefold())
    value = "".join(char for char in value if not unicodedata.combining(char))
    value = re.sub(r"\s*[.:]\s*", ":", value)
    return re.sub(r"\s*[-–]\s*", "-", re.sub(r"\s+", " ", value.strip()))


def extract(text):
    references = list(REFERENCE.finditer(text))
    # Os números das referências são avaliados na categoria própria.
    without_references = REFERENCE.sub(" ", text)
    return {
        "numbers": Counter(NUMBER.findall(without_references)),
        "references": Counter(reference_key(match.group()) for match in references),
        "quotes": Counter(next(part for part in match.groups() if part)
                          for match in QUOTES.finditer(text)),
    }


def compare(original, revision):
    before, after = extract(original), extract(revision)
    result = {}
    for category in before:
        result[category] = {
            "removed": dict(sorted((before[category] - after[category]).items())),
            "added": dict(sorted((after[category] - before[category]).items())),
        }
    return result


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description="Compare números, referências bíblicas e citações literais.",
        epilog="Triagem literal. A revisão humana de sentido e fontes continua necessária.",
    )
    parser.add_argument("original", type=Path, help="Arquivo original em UTF-8")
    parser.add_argument("revision", type=Path, help="Arquivo revisado em UTF-8")
    parser.add_argument("--json", action="store_true", help="Exiba o resultado em JSON")
    args = parser.parse_args(argv)
    try:
        original = args.original.read_text(encoding="utf-8-sig")
        revision = args.revision.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(f"Erro ao ler arquivo UTF-8: {exc}", file=sys.stderr)
        return 2
    result = compare(original, revision)
    changed = any(group["removed"] or group["added"] for group in result.values())
    if args.json:
        print(json.dumps({"changed": changed, "differences": result},
                         ensure_ascii=False, indent=2))
    elif not changed:
        print("Nenhuma diferença literal encontrada nas categorias verificadas.")
        print("Revise também o sentido, pois esta ferramenta faz apenas triagem literal.")
    else:
        for category, label in (("numbers", "Números"),
                                ("references", "Referências bíblicas"),
                                ("quotes", "Citações")):
            group = result[category]
            for direction, title in (("removed", "A menos"), ("added", "A mais")):
                for value, count in group[direction].items():
                    print(f"{label} — {title}: {value} (quantidade: {count})")
        print("Compare o contexto e confira as fontes antes de aceitar alterações.")
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main())
