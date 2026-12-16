# Kit de escrita

[![Testes de instalação](https://github.com/kaeldias/kit-de-escrita/actions/workflows/install.yml/badge.svg)](https://github.com/kaeldias/kit-de-escrita/actions/workflows/install.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB)](https://www.python.org/downloads/)
[![Sistemas](https://img.shields.io/badge/sistemas-Windows%20%7C%20macOS%20%7C%20Linux-555)](#instalação)
[![Código MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-green)](LICENSES/MIT.txt)
[![Textos CC BY 4.0](https://img.shields.io/badge/textos-CC%20BY%204.0-lightgrey)](LICENSES/CC-BY-4.0.txt)

Um conjunto de modelos para planejar, escrever e revisar textos, roteiros e legendas. Funciona com qualquer editor; o uso de IA é opcional.

Os modelos Markdown abrem em qualquer editor de texto. O instalador e as ferramentas funcionam no Windows, macOS e Linux com Python 3.10+ e dependem apenas da CPU.

[English](README.md) · [Baixar ZIP](https://github.com/kaeldias/kit-de-escrita/archive/refs/heads/main.zip) · [Catálogo por tarefa](docs/catalogo.pt-BR.md) · [Continuidade entre IAs](AGENTS.md) · [Novidades](CHANGELOG.md)

## Sumário

- [Comece em três passos](#comece-em-três-passos)
- [Um roteiro do Sael: O Soldado Desarmado](#um-roteiro-do-sael-o-soldado-desarmado)
- [Use seu assistente de IA](#use-seu-assistente-de-ia)
- [Modelos](#modelos)
- [Ferramentas](#ferramentas)
- [Confira o que mudou na revisão](#confira-o-que-mudou-na-revisão)
- [Pesquisa de fontes e mídia](#pesquisa-de-fontes-e-mídia)
- [Instalação](#instalação)
- [Seu primeiro projeto](#seu-primeiro-projeto)
- [Continuidade da escrita para a edição](#continuidade-da-escrita-para-a-edição)
- [Uso com agentes de IA](#uso-com-agentes-de-ia)
- [Problemas comuns](#problemas-comuns)
- [Contribuir](#contribuir)
- [Privacidade, publicação e licença](#privacidade-publicação-e-licença)

## Comece em três passos

1. [Baixe o ZIP](https://github.com/kaeldias/kit-de-escrita/archive/refs/heads/main.zip) e extraia.
2. Abra o terminal na pasta extraída e rode o instalador do seu sistema:

   ```powershell
   # Windows
   powershell -ExecutionPolicy Bypass -File .\install.ps1
   ```

   ```bash
   # macOS ou Linux
   sh install.sh
   ```

3. Abra **projeto-inicial/briefing.md**, preencha o objetivo e o público, e escreva a primeira versão em **rascunho.md**.

**Prefere instalar pelo chat?** Extraia o ZIP, abra a pasta inteira no seu assistente e cole: “Leia o README.pt-BR.md desta pasta, execute o instalador adequado ao meu sistema e me guie no primeiro exercício.” Se o aplicativo pedir permissão para usar o terminal, confira o comando exibido.

## Um roteiro do Sael: O Soldado Desarmado

> Tá vendo aquele cara quase levando uma bota na cara? É, esse sou eu. Meu nome é Desmond Doss.

Sael Dias abre a Parte 1 com uma fala dramatizada. “Aquele cara” põe o público no alojamento, olhando de fora. “Esse sou eu” muda quem está contando a história. O nome vem por último, quando já queremos saber o que aconteceu com ele. [Veja como a abertura ficou na edição](https://github.com/kaeldias/kit-de-edicao/blob/main/exemplos/soldado-desarmado/abertura.gif). Para escrever uma abertura como esta, comece pelo modelo de [roteiro audiovisual](modelos/roteiro-audiovisual.md) e pelo banco de [ganchos](modelos/ganchos.md).

## Use seu assistente de IA

Execute o instalador e abra a pasta extraída do kit como área de trabalho.

| Aplicativo | Onde o kit registra as skills |
|---|---|
| Codex | `.agents/skills` |
| Google Antigravity | `.agents/skills` |
| Claude Code | `.claude/skills` |
| VS Code com GitHub Copilot | `.github/skills`. Abra o Copilot Chat na pasta e use um plano compatível. |

Inicie uma conversa e peça para usar kit-writing-coach para orientar seu primeiro texto. Se o assistente não mostrar a skill, recarregue a pasta ou peça para ler skills/kit-writing-coach/SKILL.md. O instalador registra as instruções no projeto. A instalação dos aplicativos e a configuração das contas são etapas próprias de cada serviço.

Este primeiro pedido funciona em qualquer um dos aplicativos:

> Use kit-writing-coach. Me acompanhe no primeiro exemplo, uma etapa por vez. Explique o que muda em cada etapa e me deixe conferir o resultado. Salve nosso progresso no CONTINUAR.md do meu projeto para eu continuar com outra IA.

| Skill | Para que serve |
|---|---|
| [kit-writing-coach](skills/kit-writing-coach/SKILL.md) | Acompanha quem está começando, do briefing ao texto revisado, e registra a continuidade em `CONTINUAR.md`. |
| [humanizer](skills/humanizer/SKILL.md) | Revisa padrões de escrita com cara de IA sem mudar o sentido. Instruções em inglês. Skill de terceiros, com [licença MIT](skills/humanizer/LICENSE). |
| [obsidian-markdown](skills/obsidian-markdown/SKILL.md) | Escreve notas no Markdown do Obsidian, com links, incorporações e propriedades. Skill de terceiros, com [licença MIT](skills/obsidian-markdown/LICENSE). |

## Modelos

Copie o modelo escolhido para sua pasta de projeto e preencha. Cada modelo existe em português, na pasta `modelos/`, e em inglês, na pasta `models/`.

| Modelo | Para quê |
|---|---|
| [Briefing](modelos/briefing.md) | Definir objetivo, público, formato e como saber que ficou pronto. |
| [Roteiro audiovisual](modelos/roteiro-audiovisual.md) | Planejar imagem, fala e tempo de um vídeo. |
| [Texto](modelos/texto.md) | Artigo, reflexão ou fala. |
| [Legenda](modelos/legenda.md) | Texto que acompanha uma publicação. |
| [Carrossel](modelos/carrossel.md) | Post de vários cartões. |
| [Ganchos](modelos/ganchos.md) | Abrir com força e auditar a abertura. |
| [Estrutura](modelos/estrutura.md) | Dar forma à história: tensão, virada e desfecho. |
| [Perfil de voz](modelos/voz.md) | Manter a voz do autor, com um exemplo preenchido. |
| [Pesquisa](modelos/pesquisa.md) | Registrar fontes e o que cada uma realmente diz. |
| [Texto acadêmico](modelos/academico.md) | Argumento, evidências e verificação de citações. |
| [Contexto bíblico](modelos/contexto-biblico.md) | Separar texto, interpretação e aplicação. |
| [Revisão](modelos/revisao.md) | Conferir clareza, voz, fatos, ritmo e créditos. |
| [Continuidade](modelos/continuidade.md) | Passar o projeto para outra pessoa ou IA. |

O [catálogo de escrita](docs/catalogo.pt-BR.md) indica o que fazer depois de cada modelo. Veja também um [exemplo fictício completo](exemplos/exemplo.md).

### Por onde começar

1. Copie [o briefing](modelos/briefing.md) e defina objetivo, público e formato.
2. Escolha [roteiro audiovisual](modelos/roteiro-audiovisual.md), [texto](modelos/texto.md) ou [legenda](modelos/legenda.md). Use [pesquisa](modelos/pesquisa.md) para registrar fontes.
3. Revise com [o guia de edição](modelos/revisao.md). Em textos sobre a Bíblia, use também [leitura de contexto](modelos/contexto-biblico.md).
4. Para outro agente continuar o trabalho, preencha [continuidade](modelos/continuidade.md).

## Ferramentas

Execute os comandos na pasta do kit, com Python 3.10+ instalado (se ainda não tiver, instale-o primeiro).

### Estimar a duração de uma fala

    python ferramentas/estimar_duracao.py exemplos/fala.txt

Saída esperada: `Palavras: 43` e `Duração estimada: 0 min 18 s`. A estimativa usa 140 palavras por minuto por padrão. Para ajustar a velocidade, acrescente, por exemplo, --palavras-por-minuto 120. A duração real depende das pausas e da interpretação.

### Quebrar um roteiro em cenas e planos

    python ferramentas/quebrar_roteiro.py exemplos/roteiro.txt --formato md

Saída esperada: três cenas, a personagem NARRAÇÃO e uma lista de planos sugeridos para cada cena. O roteiro precisa ter cenas começando com INT. ou EXT. e personagens em MAIÚSCULAS. Sem `--formato md`, a saída é um JSON; use `--saida quebra.json` para gravar em arquivo. Ajuste os planos antes de gravar.

### Revisar um texto antes de publicar

    python ferramentas/revisar_texto.py exemplos/fala.txt

Saída esperada: `Palavras: 43`, `Duração estimada: 0 min 18 s` e `Nenhum apontamento.` A ferramenta não altera o arquivo. Ela aponta, com o número da linha, expressões genéricas de texto feito por IA, a fórmula "não apenas... mas também", travessões, frases acima de 30 palavras e palavras de seis letras ou mais repetidas três vezes no mesmo parágrafo. Ajuste o limite com `--frase-max 25`, confira um texto em inglês com `--idioma en` e use `--json` para outra ferramenta ler o resultado. Com `--estrito`, termina com erro quando há apontamentos, o que serve para verificações automáticas. Os apontamentos são sugestões; quem decide é quem escreve.

## Confira o que mudou na revisão

Compare duas cópias em texto UTF-8 com `python tools/check_revision.py original.txt revisao.txt`. A ferramenta sinaliza mudanças em números, referências bíblicas e citações entre aspas. Roda localmente e preserva os arquivos. [Exemplo e limites da conferência](docs/catalogo.pt-BR.md#fidelidade-da-revisão).

## Pesquisa de fontes e mídia

Use Python 3.10+ na raiz do kit. A consulta retorna até cinco registros e tenta outra fonte em caso de erro ou falta de resultados. [Exemplos, licenças e uso sem internet](docs/sources.md).

~~~sh
python -X utf8 tools/kit_sources.py livro "Dom Casmurro"
python -X utf8 tools/kit_sources.py livro "Dom Casmurro" --offline
~~~

[Pratique três aberturas para a mesma história](docs/openings.md) e leve a versão escolhida para a edição.

## Instalação

### Windows

Dentro desta pasta, execute:

    powershell -ExecutionPolicy Bypass -File .\install.ps1

O instalador procura Python 3.10 ou superior e, se necessário, tenta instalar Python 3.12 para o usuário com winget. Depois instala a skill incluída e confere o exemplo do estimador. A instalação para o usuário não exige administrador quando essa opção está disponível. Se o PowerShell ainda não encontrar o Python recém-instalado, abra uma nova janela e repita o comando.

### macOS e Linux

Execute:

    sh install.sh

Quando falta Python, o script tenta instalar via Homebrew, apt-get ou dnf. No Linux, o gerenciador pode solicitar sudo. Se não houver gerenciador ou permissão, o script informa como prosseguir.

O instalador também atende pelos nomes `instalar.ps1` e `instalar.sh`, os mesmos do kit de edição.

### O que o instalador faz

O instalador registra as skills incluídas nas pastas .agents/skills, .claude/skills e .github/skills deste repositório, com referências aos originais em skills/. Também cria projeto-inicial com briefing, rascunho e nota de continuidade. Se o Python já estiver disponível, a instalação funciona sem internet. A instalação do Python precisa de internet. Veja o tratamento de arquivos existentes no [instalador](tools/install_skills.py). Os [testes de instalação](https://github.com/kaeldias/kit-de-escrita/actions/workflows/install.yml) mostram o resultado mais recente em cada sistema.

## Seu primeiro projeto

Após a instalação, abra **projeto-inicial/briefing.md** e preencha o objetivo e o público. Escreva a primeira versão em **rascunho.md** e registre aprovações e o próximo passo em **CONTINUAR.md** para a próxima IA. Os arquivos trazem instruções em português e inglês. A pasta é ignorada pelo Git, e executar o instalador novamente preserva o que você já escreveu.

## Continuidade da escrita para a edição

Depois de aprovar o roteiro e a narração, preencha o [modelo de continuidade](modelos/continuidade.md). Por exemplo, registre o arquivo da narração, a versão e quem aprovou. Anote que outra IA deve editar a imagem sobre o áudio existente e conferir as legendas. Entregue à próxima IA o registro e os arquivos autorizados. Ela poderá usar o [kit de edição](https://github.com/kaeldias/kit-de-edicao/blob/main/README.pt-BR.md), executar a revisão e anotar o resultado e o próximo teste.

## Uso com agentes de IA

Os modelos podem ser preenchidos por você ou por um agente. Compartilhe somente material autorizado. Apresente referências de estilo que possam ser usadas e verifique fatos, citações e resultado final. A skill opcional [humanizer](skills/humanizer/SKILL.md) ajuda a revisar padrões de escrita; ela contém instruções em inglês e mantém a licença e a atribuição de seu autor em [LICENSE](skills/humanizer/LICENSE).

O [Obsidian](https://obsidian.md/) pode abrir a pasta como cofre de notas. Sua sintaxe especial é opcional. Para divulgação de um projeto, adapte o texto ao público com técnicas de copywriting, preservando a voz do autor e evitando promessas sem evidência.

## Problemas comuns

Comece pelo diagnóstico. Ele não altera nada e diz o que falta e como resolver:

```bash
python tools/diagnostico.py
```

- O Windows não encontra o Python logo depois da instalação: feche e abra o PowerShell e rode o instalador de novo.
- A skill não aparece no assistente: recarregue a pasta ou abra um novo chat e peça para ler `AGENTS.md` e `skills/kit-writing-coach/SKILL.md`.
- `quebrar_roteiro.py` diz que não encontrou cenas: cada cena precisa começar com INT. ou EXT., como em [exemplos/roteiro.txt](exemplos/roteiro.txt).
- A ferramenta recusou a saída: ela não sobrescreve arquivos. Escolha um nome que ainda não exista.
- A duração estimada não bate com a gravação: grave um trecho, compare e ajuste `--palavras-por-minuto`.

Se o problema continuar, [abra uma issue](https://github.com/kaeldias/kit-de-escrita/issues/new/choose) com o comando, a mensagem de erro e o resumo final do diagnóstico.

## Contribuir

Correções, relatos de problemas e sugestões de modelos são bem-vindos. Veja [como contribuir](CONTRIBUTING.md). As mudanças de cada versão ficam em [CHANGELOG.md](CHANGELOG.md). Se algo não funcionar, [abra uma issue](https://github.com/kaeldias/kit-de-escrita/issues/new/choose) com o sistema, o comando e a mensagem de erro. Quem participa segue o [código de conduta](CODE_OF_CONDUCT.md).

## Privacidade, publicação e licença

Este diretório é uma seleção preparada para publicação, sem projetos reais, gravações ou credenciais. Antes de publicar, revise o conteúdo e o histórico que vier a criar. Os arquivos gerados por você continuam sob sua responsabilidade.

O código está sob MIT e os textos e modelos próprios sob CC BY 4.0; consulte [LICENSE.md](LICENSE.md). As skills de terceiros possuem licença própria.
