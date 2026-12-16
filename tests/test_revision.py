import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "check_revision.py"
sys.path.insert(0, str(SCRIPT.parent))
from check_revision import compare


class RevisionComparisonTests(unittest.TestCase):
    def test_reference_normalization_and_number_isolation(self):
        result = compare("João 3.16 e 1 Coríntios 13:4.", "Joao 3:16 e 1 coríntios 13.4.")
        self.assertFalse(any(part for group in result.values() for part in group.values()))

    def test_biblical_change_with_repeated_reference(self):
        result = compare("João 3:16; João 3:16", "João 3:16; João 3:17")
        self.assertEqual(result["references"]["removed"], {"joao 3:16": 1})
        self.assertEqual(result["references"]["added"], {"joao 3:17": 1})
        self.assertEqual(result["numbers"], {"removed": {}, "added": {}})

    def test_repeated_and_decimal_numbers(self):
        result = compare("7 dias, 7 igrejas e 2,5 horas", "7 dias e 2,6 horas")
        self.assertEqual(result["numbers"]["removed"], {"2,5": 1, "7": 1})
        self.assertEqual(result["numbers"]["added"], {"2,6": 1})

    def test_curly_quotes_are_compared_by_content_and_count(self):
        result = compare('“Graça e paz” e "Graça e paz"', '«Graça e paz» e “Graça ou paz”')
        self.assertEqual(result["quotes"]["removed"], {"Graça e paz": 1})
        self.assertEqual(result["quotes"]["added"], {"Graça ou paz": 1})

    def test_cli_json_and_input_errors(self):
        with tempfile.TemporaryDirectory() as temp:
            original = Path(temp) / "original.txt"
            revision = Path(temp) / "revision.txt"
            original.write_text("João 3.16 diz “Deus amou”", encoding="utf-8")
            revision.write_text("João 3:17 diz “Deus ama”", encoding="utf-8")
            env = dict(os.environ, PYTHONUTF8="1")
            command = [sys.executable, str(SCRIPT), str(original), str(revision)]
            result = subprocess.run(command + ["--json"], capture_output=True, text=True,
                                    encoding="utf-8", env=env, check=False)
            self.assertEqual(result.returncode, 1)
            self.assertTrue(json.loads(result.stdout)["changed"])
            revision.write_text(original.read_text(encoding="utf-8"), encoding="utf-8")
            self.assertEqual(subprocess.run(command, capture_output=True, env=env).returncode, 0)
            revision.write_bytes(b"\xff")
            self.assertEqual(subprocess.run(command, capture_output=True, env=env).returncode, 2)
            missing = [sys.executable, str(SCRIPT), str(original), str(Path(temp) / "missing")]
            self.assertEqual(subprocess.run(missing, capture_output=True, env=env).returncode, 2)


if __name__ == "__main__":
    unittest.main()
