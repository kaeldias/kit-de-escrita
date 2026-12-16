# Writing Kit

[![Installation checks](https://github.com/kaeldias/kit-de-escrita/actions/workflows/install.yml/badge.svg)](https://github.com/kaeldias/kit-de-escrita/actions/workflows/install.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB)](https://www.python.org/downloads/)
[![Platforms](https://img.shields.io/badge/platforms-Windows%20%7C%20macOS%20%7C%20Linux-555)](#installation)
[![Code: MIT](https://img.shields.io/badge/code-MIT-green)](LICENSES/MIT.txt)
[![Texts: CC BY 4.0](https://img.shields.io/badge/texts-CC%20BY%204.0-lightgrey)](LICENSES/CC-BY-4.0.txt)

Writing templates for audiovisual scripts, short-form captions, research, biblical context, and editorial review. Use them in any text editor, on your own or with an AI assistant.

The Markdown templates open in any plain-text editor. The installer and tools work on Windows, macOS and Linux with Python 3.10+ and use only the CPU.

[Português brasileiro](README.pt-BR.md) · [Download ZIP](https://github.com/kaeldias/kit-de-escrita/archive/refs/heads/main.zip) · [Catalog by task](docs/catalog.en.md) · [AI handoff](AGENTS.md) · [Changelog](CHANGELOG.md)

## Contents

- [Get started in three steps](#get-started-in-three-steps)
- [A script by Sael: O Soldado Desarmado](#a-script-by-sael-o-soldado-desarmado)
- [Use your AI assistant](#use-your-ai-assistant)
- [Templates](#templates)
- [Tools](#tools)
- [Check a revision](#check-a-revision)
- [Research and media search](#research-and-media-search)
- [Installation](#installation)
- [Your first project](#your-first-project)
- [Handoff to video editing](#handoff-to-video-editing)
- [Working with AI and notes](#working-with-ai-and-notes)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [Privacy, publishing and license](#privacy-publishing-and-license)

## Get started in three steps

1. [Download the ZIP](https://github.com/kaeldias/kit-de-escrita/archive/refs/heads/main.zip) and extract it.
2. Open a terminal in the extracted folder and run the installer for your system:

   ```powershell
   # Windows
   powershell -ExecutionPolicy Bypass -File .\install.ps1
   ```

   ```bash
   # macOS or Linux
   sh install.sh
   ```

3. Open **projeto-inicial/briefing.md**, fill in your goal and audience, and write the first version in **rascunho.md**.

**Prefer to install from chat?** Extract the ZIP, open the entire folder in your assistant and paste: “Read this folder’s README.md, run the installer for my operating system, then guide me through my first exercise.” If the app asks for terminal access, review the command it displays.

## A script by Sael: O Soldado Desarmado

> Tá vendo aquele cara quase levando uma bota na cara? É, esse sou eu. Meu nome é Desmond Doss.

In English: “See that guy about to get a boot in the face? Yeah, that’s me. My name is Desmond Doss.” Sael Dias opens Part 1 with a dramatized line. “That guy” puts us in the barracks watching someone else. “That’s me” changes who is telling the story. His name comes last, once we want to know what happened to him. [Watch the opening cut](https://github.com/kaeldias/kit-de-edicao/blob/main/exemplos/soldado-desarmado/abertura.gif). To write an opening like this one, start from the [audiovisual script](models/audiovisual-script.md) template and the [hooks](models/hooks.md) bank.

## Use your AI assistant

Run the installer first, then open the extracted kit folder as the workspace.

| App | Where the kit registers skills |
|---|---|
| Codex | `.agents/skills` |
| Google Antigravity | `.agents/skills` |
| Claude Code | `.claude/skills` |
| VS Code with GitHub Copilot | `.github/skills`. Open Copilot Chat in the workspace and use a compatible Copilot plan. |

Start a chat and ask it to use kit-writing-coach to guide your first text. If the assistant does not show the skill, reload the workspace or ask it to read skills/kit-writing-coach/SKILL.md. The installer registers project-level instructions. Install and configure the assistant apps and their accounts separately.

This first message works in any of these apps:

> Use kit-writing-coach. Walk me through the first example one step at a time. Explain what each step changes and let me inspect the result. Save our progress in my project’s CONTINUAR.md so I can continue with another assistant.

| Skill | What it does |
|---|---|
| [kit-writing-coach](skills/kit-writing-coach/SKILL.md) | Guides beginners from a brief to a reviewed text and records the handoff in `CONTINUAR.md`. |
| [humanizer](skills/humanizer/SKILL.md) | Reviews AI-sounding patterns without changing meaning. Credited to Siqi Chen, under its [own MIT license](skills/humanizer/LICENSE). |
| [obsidian-markdown](skills/obsidian-markdown/SKILL.md) | Writes Obsidian Flavored Markdown with wikilinks, embeds and properties. Third-party skill under the [MIT license](skills/obsidian-markdown/LICENSE). |

## Templates

Copy a template to your project folder and fill it in. Each template exists in English under `models/` and in Portuguese under `modelos/`.

| Template | What for |
|---|---|
| [Brief](models/brief.md) | Define the goal, audience, format and what done looks like. |
| [Audiovisual script](models/audiovisual-script.md) | Plan picture, speech and timing for a video. |
| [Text](models/text.md) | An article, reflection or talk. |
| [Caption](models/caption.md) | Text that goes with a post. |
| [Carousel](models/carousel.md) | A multi-slide post. |
| [Hooks](models/hooks.md) | Open strongly and audit the opening. |
| [Story structure](models/structure.md) | Shape the story: tension, turn and payoff. |
| [Voice profile](models/voice.md) | Keep the author's voice, with a filled-in example. |
| [Research](models/research.md) | Record sources and what each one actually says. |
| [Academic writing](models/academic.md) | Argument, evidence and citation checks. |
| [Biblical context](models/biblical-context.md) | Separate the text, its interpretation and its application. |
| [Review](models/review.md) | Check clarity, voice, facts, rhythm and credits. |
| [Continuity](models/continuity.md) | Hand the project to another person or assistant. |

The [writing catalog](docs/catalog.en.md) says what to do after each template. A [fictional example](examples/example.md) brings these templates together. The original [Portuguese templates](modelos/) and [example](exemplos/exemplo.md) are available.

### Where to start

1. Copy the [brief](models/brief.md) to define the reader, goal, format, and sources.
2. Choose an [audiovisual script](models/audiovisual-script.md), [article](models/text.md), or [social caption](models/caption.md). Record sources in [research](models/research.md).
3. Use the [review checklist](models/review.md). For biblical writing, use [biblical context](models/biblical-context.md).
4. For a person or agent continuing the project, fill in the [handoff](models/continuity.md).

## Tools

Run these commands from the repository folder with Python 3.10+. The scripts accept UTF-8 text and print results in Portuguese.

### Estimate spoken duration

    python ferramentas/estimar_duracao.py examples/speech.txt

“Palavras” means word count and “Duração estimada” means estimated duration. It defaults to 140 words per minute. Set another speed with --palavras-por-minuto 120. Expected output for the example: `Palavras: 45` and `Duração estimada: 0 min 19 s` (0 min 22 s at 120 words per minute). Compare the estimate with a recording, including real pauses and delivery.

### Break a script into scenes and shots

    python ferramentas/quebrar_roteiro.py examples/script.txt --formato md

Expected output: three scenes, the NARRATION character and a suggested shot list for each scene. The script needs scenes starting with INT. or EXT. and characters in ALL CAPS. Without `--formato md` the output is JSON; add `--saida breakdown.json` to write it to a file. Adjust the shot list before shooting.

### Review a text before publishing

    python ferramentas/revisar_texto.py examples/speech.txt --idioma en

Expected output: `Palavras: 45`, `Duração estimada: 0 min 19 s` and `Nenhum apontamento.` (no findings). The tool never changes the file. It points out, with line numbers, generic AI phrases, the "not only... but also" formula, em and en dashes, sentences over 30 words, and words of six letters or more repeated three times in one paragraph. Without `--idioma en` it checks Portuguese phrases. Change the limit with `--frase-max 25`, use `--json` for machine-readable output, and add `--estrito` to exit with an error when anything is found, which suits automated checks. The findings are suggestions; the writer decides.

## Check a revision

Run `python tools/check_revision.py original.txt revision.txt` on two UTF-8 text files. This offline check flags changes to numbers, Portuguese Bible references and quoted passages. [Example and limitations](docs/catalog.en.md#revision-check).

## Research and media search

Run from the kit root with Python 3.10+. [Search examples, licensing and offline use](docs/sources.md).

Try `python -X utf8 tools/kit_sources.py livro "Dom Casmurro"`. Repeat with `--offline` to check the cache. [Write three openings for one story](docs/openings.md).

## Installation

### Windows

From this repository folder run:

    powershell -ExecutionPolicy Bypass -File .\install.ps1

The installer finds Python 3.10 or newer, or attempts a per-user Python 3.12 install through winget. It then runs the bundled skill installer and checks the spoken-duration example. The installer does not require administrator privileges when per-user Python installation is available. If Python was installed during this run and cannot be found, reopen PowerShell and retry.

### macOS and Linux

Run:

    sh install.sh

If Python is missing, the script tries Homebrew, apt-get, or dnf. Linux package installation may require sudo. It gives instructions if no supported manager or sufficient access is available.

The installer also answers to `instalar.ps1` and `instalar.sh`, the names used by the video editing kit.

### What the installer does

The skill installer registers bundled skills in this checkout's .agents/skills, .claude/skills and .github/skills folders with references to the originals in skills/. It also creates projeto-inicial with a brief, a draft and a handoff note. The installer runs offline when Python is already available. The bootstrap step needs internet when it installs Python. See [skill installation details](tools/install_skills.py) for conflict handling: the installer writes a small reference file for each bundled skill, and if a file with the same name already exists and was not created by the installer, it stops and preserves the user's file instead of overwriting it. The [installation checks](https://github.com/kaeldias/kit-de-escrita/actions/workflows/install.yml) show the latest run on each system.

## Your first project

After installation, open **projeto-inicial/briefing.md** and fill in your goal and audience. Write the first version in **rascunho.md** and use **CONTINUAR.md** to record approvals and the next step for another agent. These files contain prompts in Portuguese and English. They are ignored by Git, and re-running the installer preserves existing work.

## Handoff to video editing

After approving a script and narration, fill in the [handoff template](models/continuity.md). For example, record the approved narration file, version and approver, then note that a second agent should edit picture to the existing audio and verify captions. Give the next agent the handoff and the authorized files. It can continue with the [video editing kit](https://github.com/kaeldias/kit-de-edicao), run its review tools, and record the result and next test in the handoff.

## Working with AI and notes

The templates can be filled in by you or by an agent. Share only authorized material, provide style references you are allowed to use, and check facts, quotations and the final result. The included [Humanizer skill](skills/humanizer/SKILL.md) helps review generic phrasing while preserving meaning. Review facts, quotations, and the final text yourself.

You can open this folder as an [Obsidian](https://obsidian.md/) vault if you prefer linked notes. Ordinary Markdown editors work too. For promotion, adapt the caption and briefing templates to the audience and make claims that evidence supports.

## Troubleshooting

Start with the readiness check. It changes nothing and tells you what is missing and how to fix it:

```bash
python tools/diagnostico.py
```

- Windows cannot find Python right after installation: close and reopen PowerShell, then run the installer again.
- The skill does not show up in your assistant: reload the folder or start a new chat and ask it to read `AGENTS.md` and `skills/kit-writing-coach/SKILL.md`.
- `quebrar_roteiro.py` says it found no scenes: each scene must start with INT. or EXT., as in [examples/script.txt](examples/script.txt).
- A tool refused the output path: tools never overwrite files. Pick a name that does not exist yet.
- The estimated duration does not match your recording: record a passage, compare, and adjust `--palavras-por-minuto`.

If the problem persists, [open an issue](https://github.com/kaeldias/kit-de-escrita/issues/new/choose) with the command, the error message and the summary at the end of the readiness check.

## Contributing

Fixes, bug reports and template ideas are welcome. See [how to contribute](CONTRIBUTING.md). Changes in each version are listed in the [changelog](CHANGELOG.md). If something does not work, [open an issue](https://github.com/kaeldias/kit-de-escrita/issues/new/choose) with your system, the command and the error message. Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md).

## Privacy, publishing and license

This folder is a selection prepared for publication, without real projects, recordings or credentials. Before publishing, review the content and any history you create. Files you generate remain your responsibility.

Original code is MIT licensed and original text and templates use CC BY 4.0. Third-party material keeps its own license. See [LICENSE.md](LICENSE.md).
