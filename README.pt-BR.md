# Kit de Escrita

[Baixar ZIP](https://github.com/kaeldias/kit-de-escrita/archive/refs/heads/main.zip) · [Testes de instalação](https://github.com/kaeldias/kit-de-escrita/actions/workflows/install.yml) · [Continuidade entre IAs](AGENTS.md)

## Um roteiro do Sael · O Soldado Desarmado

> Tá vendo aquele cara quase levando uma bota na cara? É, esse sou eu. Meu nome é Desmond Doss.

Sael Dias abre a Parte 1 com uma fala dramatizada. “Aquele cara” põe o público no alojamento, olhando de fora. “Esse sou eu” muda quem está contando a história. O nome vem por último, quando já queremos saber o que aconteceu com ele. [Veja como a abertura ficou na edição](https://github.com/kaeldias/kit-de-edicao/blob/main/exemplos/soldado-desarmado/abertura.gif). Para escrever uma abertura como esta, comece pelo modelo de [roteiro audiovisual](modelos/roteiro-audiovisual.md).

Primeira vez aqui? Extraia o ZIP, abra o terminal na pasta extraída e execute o instalador abaixo para seu sistema.

**Prefere instalar pelo chat?** Extraia o ZIP, abra a pasta inteira no seu assistente e cole: “Leia o README.pt-BR.md desta pasta, execute o instalador adequado ao meu sistema e me guie no primeiro exercício.” Se o aplicativo pedir permissão para usar o terminal, confira o comando exibido.

[English](README.md)

Um conjunto de modelos para planejar, escrever e revisar textos, roteiros e legendas. Funciona com qualquer editor; o uso de IA é opcional.

Os modelos Markdown abrem em qualquer editor de texto. O instalador e o estimador de duração funcionam no Windows, macOS e Linux com Python 3.10+ e dependem apenas da CPU.

## Instalar no Windows, macOS ou Linux

No Windows, dentro desta pasta, execute:

    powershell -ExecutionPolicy Bypass -File .\install.ps1

O instalador procura Python 3.10 ou superior e, se necessário, tenta instalar Python 3.12 para o usuário com winget. Depois instala a skill incluída e confere o exemplo do estimador. A instalação para o usuário não exige administrador quando essa opção está disponível. Se o PowerShell ainda não encontrar o Python recém-instalado, abra uma nova janela e repita o comando.

No macOS ou Linux, execute:

    sh install.sh

Quando falta Python, o script tenta instalar via Homebrew, apt-get ou dnf. No Linux, o gerenciador pode solicitar sudo. Se não houver gerenciador ou permissão, o script informa como prosseguir.

O instalador registra as skills incluídas nas pastas .agents/skills, .claude/skills e .github/skills deste repositório, com referências aos originais em skills/. Se o Python já estiver disponível, a instalação funciona sem internet. A instalação do Python precisa de internet. Veja o tratamento de arquivos existentes no [instalador](tools/install_skills.py).

## Use seu assistente de IA

Execute o instalador e abra a pasta extraída do kit como área de trabalho.

- **Codex** e **Antigravity** encontram as skills do projeto em .agents/skills.
- **Claude Code** encontra as skills em .claude/skills.
- **VS Code com GitHub Copilot** encontra as skills em .github/skills. Abra o Copilot Chat na pasta e use um plano compatível.

Inicie uma conversa e peça para usar kit-writing-coach para orientar seu primeiro texto. Se o assistente não mostrar a skill, recarregue a pasta ou peça para ler skills/kit-writing-coach/SKILL.md. O instalador registra as instruções no projeto. A instalação dos aplicativos e a configuração das contas são etapas próprias de cada serviço.

## Seu primeiro projeto

Após a instalação, abra **projeto-inicial/briefing.md** e preencha o objetivo e o público. Escreva a primeira versão em **rascunho.md** e registre aprovações e o próximo passo em **CONTINUAR.md** para a próxima IA. Os arquivos trazem instruções em português e inglês. A pasta é ignorada pelo Git, e executar o instalador novamente preserva o que você já escreveu.

## Continuidade da escrita para a edição

Depois de aprovar o roteiro e a narração, preencha o [modelo de continuidade](modelos/continuidade.md). Por exemplo, registre o arquivo da narração, a versão e quem aprovou. Anote que outra IA deve editar a imagem sobre o áudio existente e conferir as legendas. Entregue à próxima IA o registro e os arquivos autorizados. Ela poderá usar o [kit de edição](https://github.com/kaeldias/kit-de-edicao), executar a revisão e anotar o resultado e o próximo teste.

Encontre modelos e skills por tarefa no [catálogo de escrita](docs/catalogo.pt-BR.md). Para começar com orientação, abra o kit na sua IA e conte o que deseja criar.

## Comece aqui

1. Copie [o briefing](modelos/briefing.md) e defina objetivo, público e formato.
2. Escolha [roteiro audiovisual](modelos/roteiro-audiovisual.md), [texto](modelos/texto.md) ou [legenda](modelos/legenda.md). Use [pesquisa](modelos/pesquisa.md) para registrar fontes.
3. Revise com [o guia de edição](modelos/revisao.md). Em textos sobre a Bíblia, use também [leitura de contexto](modelos/contexto-biblico.md).
4. Para outro agente continuar o trabalho, preencha [continuidade](modelos/continuidade.md).

Para texto acadêmico use o [modelo acadêmico](modelos/academico.md), e para posts de vários slides o [modelo de carrossel](modelos/carrossel.md). O [catálogo de escrita](docs/catalogo.pt-BR.md) lista todos os modelos por tarefa. Para abrir com força, use o banco de [ganchos](modelos/ganchos.md); para manter a voz, o [perfil de voz](modelos/voz.md); e para dar forma à história, a [estrutura](modelos/estrutura.md).

Veja um [exemplo fictício completo](exemplos/exemplo.md). Para estimar a duração de uma fala, com Python 3.10+ instalado (se ainda não tiver, instale-o primeiro), execute:

    python ferramentas/estimar_duracao.py exemplos/fala.txt

Saída esperada: `Palavras: 43` e `Duração estimada: 0 min 18 s`. A estimativa usa 140 palavras por minuto por padrão. Para ajustar a velocidade, acrescente, por exemplo, --palavras-por-minuto 120. A duração real depende das pausas e da interpretação.

## Uso com agentes de IA

Os modelos podem ser preenchidos por você ou por um agente. Compartilhe somente material autorizado. Apresente referências de estilo que possam ser usadas e verifique fatos, citações e resultado final. A skill opcional [humanizer](skills/humanizer/SKILL.md) ajuda a revisar padrões de escrita; ela contém instruções em inglês e mantém a licença e a atribuição de seu autor em [LICENSE](skills/humanizer/LICENSE).

## Privacidade e publicação

Este diretório é uma seleção preparada para publicação, sem projetos reais, gravações ou credenciais. Antes de publicar, revise o conteúdo e o histórico que vier a criar. Os arquivos gerados por você continuam sob sua responsabilidade. Veja as licenças dos conteúdos próprios em [LICENSE.md](LICENSE.md). A skill de terceiros possui licença própria.

## Ferramentas opcionais

O [Obsidian](https://obsidian.md/) pode abrir a pasta como cofre de notas. Sua sintaxe especial é opcional. Para divulgação de um projeto, adapte o texto ao público com técnicas de copywriting, preservando a voz do autor e evitando promessas sem evidência.

## Aprender com uma IA

Depois da instalação, abra a pasta do kit no Codex, Claude Code ou Antigravity e experimente este primeiro pedido:

> Use kit-writing-coach. Me acompanhe no primeiro exemplo, uma etapa por vez. Explique o que muda em cada etapa e me deixe conferir o resultado. Salve nosso progresso no CONTINUAR.md do meu projeto para eu continuar com outra IA.

## Confira o que mudou na revisão

Compare duas cópias em texto UTF-8 com `python tools/check_revision.py original.txt revisao.txt`. A ferramenta sinaliza mudanças em números, referências bíblicas e citações entre aspas. Roda localmente e preserva os arquivos. [Exemplo e limites da conferência](docs/catalogo.pt-BR.md#fidelidade-da-revisão).

## Pesquisa de fontes e mídia

Use Python 3.10+ na raiz do kit. A consulta retorna até cinco registros e tenta outra fonte em caso de erro ou falta de resultados. [Exemplos, licenças e uso sem internet](docs/sources.md).

~~~sh
python -X utf8 tools/kit_sources.py livro "Dom Casmurro"
python -X utf8 tools/kit_sources.py livro "Dom Casmurro" --offline
~~~

[Pratique três aberturas para a mesma história](docs/openings.md) e leve a versão escolhida para a edição.

- [Comparação local e TokenEconomizer opcional](docs/local-comparison.md)
