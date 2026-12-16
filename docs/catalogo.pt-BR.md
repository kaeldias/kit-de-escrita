# Encontre a ferramenta certa

| O que fazer | Comece por | Depois |
| --- | --- | --- |
| Definir público e objetivo | [Briefing](../modelos/briefing.md) | Escolha um formato abaixo |
| Escrever artigo, reflexão ou fala | [Texto](../modelos/texto.md) | Confira a [revisão](../modelos/revisao.md) |
| Criar roteiro para vídeo | [Roteiro audiovisual](../modelos/roteiro-audiovisual.md) | Leia em voz alta e estime a duração |
| Criar um post | [Legenda](../modelos/legenda.md) ou [carrossel](../modelos/carrossel.md) | Revise legibilidade no celular |
| Pesquisar e escrever academicamente | [Pesquisa](../modelos/pesquisa.md) e [texto acadêmico](../modelos/academico.md) | Confira citações nas fontes |
| Preparar estudo bíblico | [Contexto bíblico](../modelos/contexto-biblico.md) | Separe texto, interpretação e aplicação |
| Revisar a linguagem | [Revisão](../modelos/revisao.md) e [Humanizer](../skills/humanizer/SKILL.md) | Compare com amostra autorizada do autor |
| Achar vícios de texto feito por IA | `python ferramentas/revisar_texto.py texto.txt` | Decida caso a caso o que reescrever |
| Organizar notas vinculadas | [Skill Obsidian](../skills/obsidian-markdown/SKILL.md) | Obsidian é opcional |
| Abrir um texto com força | [Ganchos](../modelos/ganchos.md) | Teste a abertura com a auditoria do modelo |
| Manter a própria voz | [Voz](../modelos/voz.md) | Compare um parágrafo novo com o perfil |
| Estruturar uma história | [Estrutura](../modelos/estrutura.md) | Confira tensão, virada e desfecho |
| Quebrar um roteiro em cenas e planos | `python ferramentas/quebrar_roteiro.py roteiro.txt --saida quebra.json` | Ajuste os planos antes de gravar |
| Passar o projeto para outra IA ou edição | [Continuidade](../modelos/continuidade.md) | Compartilhe os arquivos autorizados |

Copie o modelo escolhido para sua pasta de projeto e preencha com suas informações. Os modelos funcionam em editores de texto e as skills podem ser lidas por assistentes com acesso a esta pasta. Para começar, use [o exemplo fictício](../exemplos/exemplo.md). Para aprender com IA, peça à skill [kit-writing-coach](../skills/kit-writing-coach/SKILL.md) para acompanhar seu projeto.

Para calcular o tempo de uma fala, execute no terminal:

    python ferramentas/estimar_duracao.py exemplos/fala.txt

Saída esperada: `Palavras: 43` e `Duração estimada: 0 min 18 s`. O resultado é uma estimativa. Leia o texto em voz alta e cronometre as pausas.

Para quebrar um roteiro em cenas, execute no terminal:

    python ferramentas/quebrar_roteiro.py roteiro.txt --saida quebra.json

Saída esperada: um JSON com cenas, personagens, falas e lista de planos. O roteiro precisa ter cenas começando com INT. ou EXT. e personagens em MAIÚSCULAS. Use `--formato md` para uma quebra legível em Markdown.

## Fidelidade da revisão

Separe um trecho autoral do mesmo gênero. Observe como a pessoa abre, faz pausas e encerra. Use esses sinais para revisar a fala, preservando citações e distinguindo relato de interpretação. Leia em voz alta e confira o texto final contra uma cópia do original.

    python tools/check_revision.py original.txt revisao.txt --json

Experimente trocar “Vieram 12 pessoas” por “Vieram 20 pessoas” e João 3.16 por João 3:17. A ferramenta aponta as perdas e os acréscimos. João 3.16 e João 3:16 são equivalentes. O relatório pode conter trechos privados. Guarde-o no projeto.

O código de saída é 0 quando as contagens coincidem, 1 quando divergem e 2 quando há erro de entrada. Use texto simples em UTF-8. A comparação por frequência pode ignorar palavras por extenso, abreviações, citações em várias linhas e mudanças de ordem ou sentido. Confira a passagem e a fonte. Antes da montagem, envie o roteiro aprovado e a lista de cenas ao [kit de edição](https://github.com/kaeldias/kit-de-edicao).
