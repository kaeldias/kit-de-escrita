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
| Organize linked notes | [Obsidian skill](../skills/obsidian-markdown/SKILL.md) | Obsidian is optional |
| Hand work to another assistant or video editor | [Continuity](../models/continuity.md) | Share authorized files |

Copy a template to your project folder and fill it in. Templates work in text editors and assistants with folder access can read the skills. Try the [fictional example](../examples/example.md). To learn with an assistant, ask [kit-writing-coach](../skills/kit-writing-coach/SKILL.md) to guide your project.

To estimate a spoken duration, run:

    python ferramentas/estimar_duracao.py examples/speech.txt

Expected output: `Palavras: 45` and `Duração estimada: 0 min 19 s`. Read the text aloud and time the actual pauses as well.
