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
revisar = carregar("revisar_texto")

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


class RevisarTexto(unittest.TestCase):
    def tipos(self, texto, **opcoes):
        return [a["tipo"] for a in revisar.revisar(texto, **opcoes)]

    def test_exemplos_sem_apontamentos(self):
        for arquivo, idioma in [("exemplos/fala.txt", "pt"), ("examples/speech.txt", "en")]:
            texto = (RAIZ / arquivo).read_text(encoding="utf-8-sig")
            self.assertEqual(revisar.revisar(texto, idioma), [], arquivo)

    def test_mesma_contagem_que_estimar_duracao(self):
        texto = (RAIZ / "exemplos" / "fala.txt").read_text(encoding="utf-8-sig")
        self.assertEqual(revisar.contar_palavras(texto), estimar.contar_palavras(texto))

    def test_expressao_formula_e_travessao(self):
        tipos = self.tipos("Vale ressaltar que o culto não apenas ensina, mas também acolhe — sempre.")
        self.assertEqual(sorted(tipos), ["expressao", "formula", "travessao"])

    def test_nao_apenas_solto_nao_e_apontado(self):
        self.assertEqual(self.tipos("Não apenas hoje. Mas também amanhã, quem sabe."), [])

    def test_frase_longa_respeita_o_limite(self):
        frase = " ".join(["ele"] * 12) + "."
        self.assertEqual(self.tipos(frase, frase_max=12), [])
        self.assertIn("frase_longa", self.tipos(frase, frase_max=11))

    def test_repeticao_no_mesmo_paragrafo(self):
        texto = "A oração muda. A oração cura. A oração sustenta.\n\nOutra oração aqui."
        achados = revisar.revisar(texto)
        self.assertEqual([(a["tipo"], a["linha"]) for a in achados], [("repeticao", 1)])

    def test_ignora_codigo_e_enderecos(self):
        texto = "Veja `vale ressaltar` e [o guia](https://exemplo.com/tapeçaria-vibrante)."
        self.assertEqual(self.tipos(texto), [])

    def test_linha_do_apontamento(self):
        achados = revisar.revisar("Primeira linha.\nSegunda — linha.")
        self.assertEqual(achados[0]["linha"], 2)

    def test_modo_estrito_sai_com_erro(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta, "texto.txt")
            arquivo.write_text("Em suma, foi bom.", encoding="utf-8")
            comando = [sys.executable, str(RAIZ / "ferramentas" / "revisar_texto.py"), str(arquivo)]
            self.assertEqual(subprocess.run(comando, capture_output=True).returncode, 0)
            self.assertEqual(subprocess.run(comando + ["--estrito"], capture_output=True).returncode, 1)


if __name__ == "__main__":
    unittest.main()
