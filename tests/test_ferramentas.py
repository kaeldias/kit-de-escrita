"""Testes rápidos das ferramentas de escrita.

Rode a partir da pasta do kit: python -m unittest discover -s tests -v
"""
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def carregar(nome):
    caminho = RAIZ / "ferramentas" / f"{nome}.py"
    spec = importlib.util.spec_from_file_location(nome, caminho)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


estimar = carregar("estimar_duracao")
quebrar = carregar("quebrar_roteiro")

ROTEIRO = """INT. CASA - DIA

Maria abre a janela.

MARIA
Bom dia.

CORTE PARA:

EXT. RUA - NOITE

João atravessa a rua devagar olhando para os dois lados antes.

JOÃO (V.O.)
Já é tarde.
"""


class EstimarDuracao(unittest.TestCase):
    def test_conta_palavras_com_acentos_e_hifens(self):
        self.assertEqual(estimar.contar_palavras("Ação, guarda-chuva e d’água."), 4)

    def test_texto_vazio(self):
        self.assertEqual(estimar.contar_palavras("  \n"), 0)

    def test_exemplos_do_readme(self):
        for arquivo, esperado in [("exemplos/fala.txt", 43), ("examples/speech.txt", 45)]:
            texto = (RAIZ / arquivo).read_text(encoding="utf-8-sig")
            self.assertEqual(estimar.contar_palavras(texto), esperado, arquivo)

    def test_velocidade_invalida_e_recusada(self):
        for valor in ["0", "-5", "nan", "inf"]:
            with self.assertRaises(Exception):
                estimar.positivo(valor)


class QuebrarRoteiro(unittest.TestCase):
    def setUp(self):
        self.cenas = quebrar.analisar(ROTEIRO.splitlines())

    def test_cenas_local_e_periodo(self):
        self.assertEqual(len(self.cenas), 2)
        self.assertEqual((self.cenas[0]["local"], self.cenas[0]["periodo"]), ("CASA", "DIA"))
        self.assertEqual((self.cenas[1]["local"], self.cenas[1]["periodo"]), ("RUA", "NOITE"))

    def test_personagem_sem_extensao(self):
        self.assertEqual(self.cenas[1]["personagens"], ["JOÃO"])
        self.assertEqual(self.cenas[1]["falas"][0]["texto"], "Já é tarde.")

    def test_transicao_nao_vira_acao(self):
        self.assertEqual(self.cenas[0]["acao"], ["Maria abre a janela."])

    def test_planos_resumem_acao_longa(self):
        planos = self.cenas[1]["planos"]
        self.assertEqual(planos[0], "Plano geral — RUA")
        self.assertTrue(planos[1].endswith("…"))
        self.assertEqual(planos[-1], "Plano médio — JOÃO")

    def test_nao_sobrescreve_saida_existente(self):
        with tempfile.TemporaryDirectory() as pasta:
            saida = Path(pasta, "quebra.json")
            saida.write_text("meu arquivo", encoding="utf-8")
            resultado = subprocess.run(
                [sys.executable, str(RAIZ / "ferramentas" / "quebrar_roteiro.py"),
                 str(RAIZ / "exemplos" / "roteiro.txt"), "--saida", str(saida)],
                capture_output=True)
            self.assertNotEqual(resultado.returncode, 0)
            self.assertEqual(saida.read_text(encoding="utf-8"), "meu arquivo")


if __name__ == "__main__":
    unittest.main()
