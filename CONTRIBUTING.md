# Como contribuir / Contributing

[Português](#português) · [English](#english)

## Português

Obrigado por ajudar a melhorar o kit. Ao participar, siga o [código de conduta](CODE_OF_CONDUCT.md). Relatos de problemas, correções de texto, modelos novos e ferramentas são bem-vindos.

### Relatar um problema

[Abra uma issue](https://github.com/kaeldias/kit-de-escrita/issues/new/choose) e informe o sistema operacional, o comando ou modelo que você usou e a mensagem de erro completa. Não cole textos pessoais nem dados de outras pessoas.

### Enviar uma mudança

1. Crie uma branch a partir de `main`.
2. Faça a mudança e rode as verificações abaixo.
3. Abra um pull request explicando o que muda para quem usa o kit e como você conferiu.

### Verificações no seu computador

A partir da pasta do kit:

```bash
sh install.sh                                                # macOS ou Linux
python3 tools/check_links.py                                 # links dos arquivos Markdown
python3 -m unittest discover -s tests                      # testes rápidos das ferramentas
python3 tools/diagnostico.py                                 # confere se o kit está pronto
python3 ferramentas/quebrar_roteiro.py exemplos/roteiro.txt --formato md
```

No Windows, use `powershell -ExecutionPolicy Bypass -File .\install.ps1` e `python tools\check_links.py`. Os mesmos testes rodam no GitHub em Windows, macOS e Linux a cada envio.

### Combinados do projeto

- Use apenas exemplos fictícios ou material que você tem direito de publicar. Não envie projetos reais, gravações, senhas ou tokens.
- Cada modelo existe em `modelos/` (português) e em `models/` (inglês). Ao criar ou mudar um, faça o mesmo no outro e atualize as tabelas dos READMEs e os catálogos em `docs/`.
- Nomes de scripts, opções e mensagens das ferramentas ficam em português.
- Ao mudar uma ferramenta, acrescente ou ajuste um teste em `tests/`.
- Em exemplos com citação bíblica, indique a tradução usada e respeite seus direitos de uso, como pede o modelo de contexto bíblico.
- Registre mudanças visíveis para quem usa o kit em [CHANGELOG.md](CHANGELOG.md).
- Ao enviar uma contribuição, você concorda em licenciá-la nos mesmos termos do kit: MIT para código e CC BY 4.0 para textos e modelos. Veja [LICENSE.md](LICENSE.md).

## English

Thank you for helping improve the kit. By taking part, you agree to follow the [code of conduct](CODE_OF_CONDUCT.md). Bug reports, text fixes, new templates and tools are welcome.

### Report a problem

[Open an issue](https://github.com/kaeldias/kit-de-escrita/issues/new/choose) with your operating system, the command or template you used and the full error message. Do not paste personal texts or other people's data.

### Send a change

1. Create a branch from `main`.
2. Make the change and run the checks below.
3. Open a pull request explaining what changes for people using the kit and how you checked it.

### Checks on your computer

From the kit folder:

```bash
sh install.sh                                                # macOS or Linux
python3 tools/check_links.py                                 # links in Markdown files
python3 -m unittest discover -s tests                      # quick tool tests
python3 tools/diagnostico.py                                 # checks the kit is ready
python3 ferramentas/quebrar_roteiro.py examples/script.txt --formato md
```

On Windows, use `powershell -ExecutionPolicy Bypass -File .\install.ps1` and `python tools\check_links.py`. The same checks run on GitHub on Windows, macOS and Linux for every push.

### Project conventions

- Use only fictional examples or material you have the right to publish. Do not commit real projects, recordings, passwords or tokens.
- Every template exists in `modelos/` (Portuguese) and `models/` (English). When you add or change one, do the same in the other and update the README tables and the catalogs in `docs/`.
- Tool script names, options and messages stay in Portuguese.
- When you change a tool, add or update a test in `tests/`.
- In examples with Bible quotations, name the translation used and respect its terms of use, as the biblical context template asks.
- Record user-visible changes in [CHANGELOG.md](CHANGELOG.md).
- By contributing, you agree to license your work under the kit's terms: MIT for code and CC BY 4.0 for texts and templates. See [LICENSE.md](LICENSE.md).
