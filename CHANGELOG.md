# Changelog

Mudanças visíveis para quem usa o kit. O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

Changes visible to people using the kit. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Não publicado / Unreleased]

### Adicionado / Added

- `ferramentas/revisar_texto.py` aponta expressões genéricas de IA, a fórmula "não apenas... mas também", travessões, frases longas e palavras repetidas no parágrafo, com o número da linha, e estima o tempo de fala. Não altera o texto. Tem `--idioma en`, `--json` e `--estrito`. / `ferramentas/revisar_texto.py` points out generic AI phrases, the "not only... but also" formula, dashes, long sentences and words repeated within a paragraph, with line numbers, and estimates speaking time. It never changes the text. Supports `--idioma en`, `--json` and `--estrito`.
- Código de conduta (`CODE_OF_CONDUCT.md`), com denúncia pelo próprio GitHub, sem e-mail pessoal. / Code of conduct (`CODE_OF_CONDUCT.md`), with reports through GitHub itself and no personal email.
- O instalador também roda como `instalar.ps1` e `instalar.sh`, os nomes do kit de edição. `install.ps1` e `install.sh` continuam valendo, e o CI testa os dois nomes. / The installer also runs as `instalar.ps1` and `instalar.sh`, the names used by the video editing kit. `install.ps1` and `install.sh` still work, and CI tests both names.
- `tools/diagnostico.py` confere Python, skills, projeto inicial e a ferramenta de duração, diz como resolver o que falta e gera um resumo para issues. / `tools/diagnostico.py` checks Python, skills, the starter project and the duration tool, explains how to fix what is missing and prints a summary for issues.
- Testes automáticos em `tests/` para estimar_duracao e quebrar_roteiro, rodados no CI. / Unit tests in `tests/` for estimar_duracao and quebrar_roteiro, run in CI.
- Seção de problemas comuns nos READMEs. / Troubleshooting section in the READMEs.
- `CITATION.cff` para citar o kit em trabalhos acadêmicos. / `CITATION.cff` for citing the kit in academic work.
- READMEs em português e inglês reorganizados: selos, sumário, início em três passos, tabela de modelos, tabela de skills e seção de ferramentas com saída esperada. / Portuguese and English READMEs reorganized: badges, contents, three-step start, templates table, skills table and a tools section with expected output.
- Roteiros de exemplo para `quebrar_roteiro.py`: `exemplos/roteiro.txt` e `examples/script.txt`. / Sample scripts for `quebrar_roteiro.py`: `exemplos/roteiro.txt` and `examples/script.txt`.
- `CONTRIBUTING.md`, modelos de issue e de pull request. / `CONTRIBUTING.md`, issue and pull request templates.
- `tools/check_links.py`, que confere links e âncoras dos arquivos Markdown. / `tools/check_links.py`, which checks links and anchors in Markdown files.
- Verificações no GitHub Actions: ajuda de cada ferramenta, resultado dos exemplos de duração, quebra dos roteiros de exemplo, paridade entre `modelos/` e `models/`, e links. / GitHub Actions checks: each tool's help, duration example results, sample script breakdown, parity between `modelos/` and `models/`, and links.

### Corrigido / Fixed

- `tools/check_links.py` aceita links e âncoras com espaço ou acento codificado (`%20`, `%C3%A7`), que antes eram dados como quebrados. / `tools/check_links.py` accepts links and anchors with encoded spaces or accents (`%20`, `%C3%A7`), which were reported as broken before.
- A lista de planos de `quebrar_roteiro.py` marca com reticências a ação resumida em seis palavras. / The shot list from `quebrar_roteiro.py` marks actions shortened to six words with an ellipsis.
- `tools/start_project.py --help` mostra a ajuda em vez de criar a pasta `projeto-inicial`. / `tools/start_project.py --help` shows help instead of creating the `projeto-inicial` folder.

## 2026-12-16

### Acrescentado / Added

- Pesquisa de fontes públicas e mídia com licença (`tools/kit_sources.py`, `tools/kit_media.py`), com cache para uso sem internet e guia em `docs/sources.md`.
- Exercício de três aberturas para a mesma história (`docs/openings.md`).

## 2026-12-14

### Acrescentado / Added

- `tools/check_revision.py` compara duas versões e aponta mudanças em números, referências bíblicas em português e citações entre aspas.
- Testes de regressão sem internet rodados no CI.

## 2026-12-10

- Modelo de voz com exemplo preenchido a partir do guia de escrita do autor. / Voice template with a filled-in example based on the author's writing guide.
