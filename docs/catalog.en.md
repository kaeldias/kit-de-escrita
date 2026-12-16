# Find the right tool

| Task | Start with | Next |
| --- | --- | --- |
| Define audience and goal | [Brief](../models/brief.md) | Choose a format below |
| Write an article, reflection or speech | [Text](../models/text.md) | Use the [review](../models/review.md) |
| Create a video script | [Audiovisual script](../models/audiovisual-script.md) | Read it aloud and estimate duration |
| Create a social post | [Caption](../models/caption.md) or [carousel](../models/carousel.md) | Check readability on a phone |
| Research and write academically | [Research](../models/research.md) and [academic writing](../models/academic.md) | Verify quotations in their sources |
| Prepare a Bible study | [Biblical context](../models/biblical-context.md) | Separate text, interpretation and application |
| Review language | [Review](../models/review.md) and [Humanizer](../skills/humanizer/SKILL.md) | Compare an authorized sample of the author's writing |
| Find AI writing habits | `python ferramentas/revisar_texto.py text.txt --idioma en` | Decide case by case what to rewrite |
| Organize linked notes | [Obsidian skill](../skills/obsidian-markdown/SKILL.md) | Obsidian is optional |
| Open a text with force | [Hooks](../models/hooks.md) | Test the opening with the model's audit |
| Keep your own voice | [Voice](../models/voice.md) | Compare a new paragraph with the profile |
| Structure a story | [Structure](../models/structure.md) | Check tension, turn and payoff |
| Break a script into scenes and shots | `python ferramentas/quebrar_roteiro.py script.txt --saida breakdown.json` | Adjust the shot list before shooting |
| Hand work to another assistant or video editor | [Continuity](../models/continuity.md) | Share authorized files |

Copy a template to your project folder and fill it in. Templates work in text editors and assistants with folder access can read the skills. Try the [fictional example](../examples/example.md). To learn with an assistant, ask [kit-writing-coach](../skills/kit-writing-coach/SKILL.md) to guide your project.

To estimate a spoken duration, run:

    python ferramentas/estimar_duracao.py examples/speech.txt

Expected output: `Palavras: 45` and `Duração estimada: 0 min 19 s`. Read the text aloud and time the actual pauses as well.

To break a script into scenes, run:

    python ferramentas/quebrar_roteiro.py script.txt --saida breakdown.json

Expected output: a JSON file with scenes, characters, lines and a shot list. The script needs scenes starting with INT. or EXT. and characters in ALL CAPS. Use `--formato md` for a readable Markdown breakdown.

## Revision check

Choose a sample by the author in the same genre. Listen for openings, pauses and endings. Read the revision aloud, keep quotations intact and distinguish testimony from interpretation.

    python tools/check_revision.py original.txt revision.txt --json

Try changing “12 people arrived” to “20 people arrived” and João 3.16 to João 3:17. Look for missing and added items. João 3.16 and João 3:16 are equivalent. Reports can contain private excerpts. Keep them in the project.

Use UTF-8 plain text. Exit 0 means matching counts, 1 means differences and 2 means input error. Bible book names are matched in Portuguese. Counts can miss spelled-out numbers, abbreviations, multiline quotes, rearrangements and changes of meaning. Check the source before handing the approved script and shot list to the [editing kit](https://github.com/kaeldias/kit-de-edicao).
