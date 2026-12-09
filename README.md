# Kit de Escrita

Um conjunto de modelos para planejar, escrever e revisar textos, roteiros e legendas. Funciona com qualquer editor; o uso de IA é opcional.

## Comece aqui

1. Copie [o briefing](modelos/briefing.md) e defina objetivo, público e formato.
2. Escolha [roteiro audiovisual](modelos/roteiro-audiovisual.md), [texto](modelos/texto.md) ou [legenda](modelos/legenda.md). Use [pesquisa](modelos/pesquisa.md) para registrar fontes.
3. Revise com [o guia de edição](modelos/revisao.md). Em textos sobre a Bíblia, use também [leitura de contexto](modelos/contexto-biblico.md).
4. Para outro agente continuar o trabalho, preencha [continuidade](modelos/continuidade.md).

Veja um [exemplo fictício completo](exemplos/exemplo.md). Para estimar a duração de uma fala, instale Python 3 e execute:

    python ferramentas/estimar_duracao.py exemplos/fala.txt

A estimativa usa 140 palavras por minuto por padrão. Para ajustar a velocidade, acrescente, por exemplo, --palavras-por-minuto 120. A duração real depende das pausas e da interpretação.

## Uso com agentes de IA

Os modelos podem ser preenchidos por você ou por um agente. Compartilhe somente material autorizado. Apresente referências de estilo que possam ser usadas e verifique fatos, citações e resultado final. A skill opcional [humanizer](skills/humanizer/SKILL.md) ajuda a revisar padrões de escrita; ela contém instruções em inglês e mantém a licença e a atribuição de seu autor em [LICENSE](skills/humanizer/LICENSE).

## Privacidade e publicação

Este diretório é uma seleção preparada para publicação, sem projetos reais, gravações ou credenciais. Antes de publicar, revise o conteúdo e o histórico que vier a criar. Os arquivos gerados por você continuam sob sua responsabilidade. Veja as licenças dos conteúdos próprios em [LICENSE.md](LICENSE.md). A skill de terceiros possui licença própria.
