# Como contribuir

Obrigado por ajudar! Issues e pull requests em português ou inglês são bem-vindos. (English: [CONTRIBUTING.md](../CONTRIBUTING.md))

## Começo rápido

1. Faça um fork, clone e, no Windows:
   ```powershell
   uv venv
   uv pip install -e ".[dev]"
   ```
2. Escolha uma issue com a etiqueta [`good first issue`](https://github.com/jeanluyac-sketch/antigravity-computer-use/labels/good%20first%20issue) e comente "quero pegar essa" para ninguém duplicar o trabalho.
3. Crie uma branch: `git checkout -b fix/descricao-curta`.
4. Faça a mudança e rode:
   ```powershell
   ruff check .
   python scripts\smoke_test.py
   python tests\test_computer_use.py   # precisa de uma área de trabalho Windows interativa
   ```
5. Abra o pull request usando o modelo. Uma mudança por PR.

## Boas primeiras contribuições

- **Documentação:** guias de configuração por cliente MCP, solução de problemas, traduções.
- **Testes:** testes unitários de funções puras, que não precisam de desktop.
- **Pequenas funcionalidades:** novos argumentos opcionais em ferramentas existentes.

Não tem Windows à mão? Documentação e traduções podem ser feitas em qualquer sistema.

## Regras do projeto

- **Segurança primeiro.** Novos caminhos de entrada precisam respeitar as proteções existentes (`respect_user_input`, `require_target_focus`, sem digitação global sem `allow_global`).
- Novas ferramentas MCP precisam de docstring (vira a descrição da ferramenta) e de uma linha na tabela do README.
- Chamadas à API do Windows ficam em `win32_core.py` / `input_ctrl.py`; `server.py` fica enxuto.
- Contribuições feitas com ajuda de IA são aceitas, mas você precisa entender e ter testado o que envia. Diga no PR que usou IA.

## Reportar bugs

Use o modelo de bug e inclua versão do Windows, do Python, cliente MCP, a chamada da ferramenta e o JSON de resposta.

Ao contribuir, você concorda que seu trabalho será licenciado sob a [Licença MIT](../LICENSE) e que seguirá o [Código de Conduta](../CODE_OF_CONDUCT.md).
