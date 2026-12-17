# Writing Kit

[Download ZIP](https://github.com/kaeldias/kit-de-escrita/archive/refs/heads/main.zip) · [Installation checks](https://github.com/kaeldias/kit-de-escrita/actions/workflows/install.yml) · [AI handoff](AGENTS.md)

## A script by Sael · O Soldado Desarmado

> Tá vendo aquele cara quase levando uma bota na cara? É, esse sou eu. Meu nome é Desmond Doss.

In English: “See that guy about to get a boot in the face? Yeah, that’s me. My name is Desmond Doss.” Sael Dias opens Part 1 with a dramatized line. “That guy” puts us in the barracks watching someone else. “That’s me” changes who is telling the story. His name comes last, once we want to know what happened to him. [Watch the opening cut](https://github.com/kaeldias/kit-de-edicao/blob/main/exemplos/soldado-desarmado/abertura.gif). To write an opening like this one, start from the [audiovisual script](models/audiovisual-script.md) template.

First time here? Extract the ZIP, open a terminal in the extracted folder, and run the installer below for your operating system.

**Prefer to install from chat?** Extract the ZIP, open the entire folder in your assistant and paste: “Read this folder’s README.md, run the installer for my operating system, then guide me through my first exercise.” If the app asks for terminal access, review the command it displays.

[Português brasileiro](README.pt-BR.md)

Writing templates for audiovisual scripts, short-form captions, research, biblical context, and editorial review. Use them in any text editor, on your own or with an AI assistant.

The Markdown templates open in any plain-text editor. The installer and speaking-time tool work on Windows, macOS and Linux with Python 3.10+ and use only the CPU.

## Install on Windows, macOS or Linux

On Windows, from this repository folder run:

    powershell -ExecutionPolicy Bypass -File .\install.ps1

The installer finds Python 3.10 or newer, or attempts a per-user Python 3.12 install through winget. It then runs the bundled skill installer and checks the spoken-duration example. The installer does not require administrator privileges when per-user Python installation is available. If Python was installed during this run and cannot be found, reopen PowerShell and retry.

On macOS or Linux, run:

    sh install.sh

If Python is missing, the script tries Homebrew, apt-get, or dnf. Linux package installation may require sudo. It gives instructions if no supported manager or sufficient access is available.

The skill installer registers bundled skills in this checkout's .agents/skills, .claude/skills and .github/skills folders with references to the originals in skills/. The installer runs offline when Python is already available. The bootstrap step needs internet when it installs Python. See [skill installation details](tools/install_skills.py) for conflict handling: the installer writes a small reference file for each bundled skill, and if a file with the same name already exists and was not created by the installer, it stops and preserves the user's file instead of overwriting it.

## Use your AI assistant

Run the installer first, then open the extracted kit folder as the workspace.

- **Codex** and **Antigravity** discover project skills under .agents/skills.
- **Claude Code** discovers them under .claude/skills.
- **VS Code with GitHub Copilot** discovers them under .github/skills. Open Copilot Chat in the workspace and use a compatible Copilot plan.

Start a chat and ask it to use kit-writing-coach to guide your first text. If the assistant does not show the skill, reload the workspace or ask it to read skills/kit-writing-coach/SKILL.md. The installer registers project-level instructions. Install and configure the assistant apps and their accounts separately.

## Your first project

After installation, open **projeto-inicial/briefing.md** and fill in your goal and audience. Write the first version in **rascunho.md** and use **CONTINUAR.md** to record approvals and the next step for another agent. These files contain prompts in Portuguese and English. They are ignored by Git, and re-running the installer preserves existing work.

## Handoff to video editing

After approving a script and narration, fill in the [handoff template](models/continuity.md). For example, record the approved narration file, version and approver, then note that a second agent should edit picture to the existing audio and verify captions. Give the next agent the handoff and the authorized files. It can continue with the [video editing kit](https://github.com/kaeldias/kit-de-edicao), run its review tools, and record the result and next test in the handoff.

Find every included template and skill by task in the [writing catalog](docs/catalog.en.md). For a guided first session, open the kit in your AI assistant and describe the piece you want to create.

## Get started

1. Copy the [brief](models/brief.md) to define the reader, goal, format, and sources.
2. Choose an [audiovisual script](models/audiovisual-script.md), [article](models/text.md), or [social caption](models/caption.md). Record sources in [research](models/research.md).
3. Use the [review checklist](models/review.md). For biblical writing, use [biblical context](models/biblical-context.md).
4. For a person or agent continuing the project, fill in the [handoff](models/continuity.md).

For academic writing use the [academic template](models/academic.md), and for multi-slide posts the [carousel template](models/carousel.md). The [writing catalog](docs/catalog.en.md) lists every template by task. For a strong opening use the [hooks](models/hooks.md) bank, for a consistent voice the [voice profile](models/voice.md), and for story shape the [story structure](models/structure.md) template.

A [fictional example](examples/example.md) brings these templates together. The original [Portuguese templates](modelos/) and [example](exemplos/exemplo.md) are available.

## Estimate spoken duration

With Python 3, run this command from the repository folder:

    python ferramentas/estimar_duracao.py examples/speech.txt

The script accepts UTF-8 text and prints results in Portuguese. “Palavras” means word count and “Duração estimada” means estimated duration. It defaults to 140 words per minute. Set another speed with --palavras-por-minuto 120. Expected output for the example: `Palavras: 45` and `Duração estimada: 0 min 19 s` (0 min 22 s at 120 words per minute). Compare the estimate with a recording, including real pauses and delivery.

## Privacy and publishing

This folder is a selection prepared for publication, without real projects, recordings or credentials. Before publishing, review the content and any history you create. Files you generate remain your responsibility. See the licenses for your own content in [LICENSE.md](LICENSE.md). Third-party skills keep their own licenses.

## Working with AI and notes

The included [Humanizer skill](skills/humanizer/SKILL.md) helps review generic phrasing while preserving meaning. It is credited to Siqi Chen and has its [own MIT license](skills/humanizer/LICENSE). Review facts, quotations, and the final text yourself.

You can open this folder as an [Obsidian](https://obsidian.md/) vault if you prefer linked notes. Ordinary Markdown editors work too. For promotion, adapt the caption and briefing templates to the audience and make claims that evidence supports.

## License

Original code is MIT licensed and original text and templates use CC BY 4.0. Third-party material keeps its own license. See [LICENSE.md](LICENSE.md).

## Learn with an assistant

Open this repository folder in Codex, Claude Code or Antigravity after setup. Try this first message:

> Use kit-writing-coach. Walk me through the first example one step at a time. Explain what each step changes and let me inspect the result. Save our progress in my project’s CONTINUAR.md so I can continue with another assistant.

## Check a revision

Run `python tools/check_revision.py original.txt revision.txt` on two UTF-8 text files. This offline check flags changes to numbers, Portuguese Bible references and quoted passages. [Example and limitations](docs/catalog.en.md#revision-check).

## Research and media search

Run from the kit root with Python 3.10+. [Search examples, licensing and offline use](docs/sources.md).

Try `python -X utf8 tools/kit_sources.py livro "Dom Casmurro"`. Repeat with `--offline` to check the cache. [Write three openings for one story](docs/openings.md).

- [Local comparison and optional TokenEconomizer](docs/local-comparison.md)
