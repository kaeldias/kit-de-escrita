"""Estima a duração de leitura de um texto de fala."""
import argparse
import math
from pathlib import Path
import re


def positivo(valor):
    numero = float(valor)
    if not math.isfinite(numero) or numero <= 0:
        raise argparse.ArgumentTypeError("a velocidade deve ser positiva e finita")
    return numero


def contar_palavras(texto):
    return len(re.findall(r"\b\w+(?:['’-]\w+)*\b", texto, flags=re.UNICODE))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path, help="arquivo de texto UTF-8")
    parser.add_argument("--palavras-por-minuto", type=positivo, default=140)
    args = parser.parse_args()
    try:
        texto = args.arquivo.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as erro:
        parser.error(f"não foi possível ler o arquivo: {erro}")
    palavras = contar_palavras(texto)
    segundos = round(palavras / args.palavras_por_minuto * 60)
    minutos, segundos = divmod(segundos, 60)
    print(f"Palavras: {palavras}")
    print(f"Duração estimada: {minutos} min {segundos:02d} s")
    print("Confira a duração com a gravação e as pausas reais.")


if __name__ == "__main__":
    main()
