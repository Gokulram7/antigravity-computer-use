# Windows Computer Use MCP (pt-BR)

Servidor MCP para um agente de IA usar apps nativos do Windows **sem roubar seu mouse, teclado ou foco** enquanto você trabalha. Funciona com Claude Desktop, Claude Code, Google Antigravity, Cursor e qualquer cliente MCP.

## Principais ideias

- **Fundo primeiro:** cliques e digitação vão direto para a janela-alvo (mensagens `WM_*` e UI Automation), sem tirar o foco.
- **Guarda de atividade:** se você mexeu no mouse ou digitou há pouco, a ação é abortada (`user_active`).
- **Trava de foco:** durante `SendInput`, o alvo é conferido a cada 16 caracteres; se o foco mudar, aborta (`focus_lost`).
- **Monitor virtual ou área de trabalho oculta** para o agente trabalhar longe da sua tela.
- **Captura mesmo com a janela coberta** (`PrintWindow`).

## Instalação rápida

Requer Windows 10/11, Python 3.11+ e [uv](https://docs.astral.sh/uv/).

```powershell
uvx --from git+https://github.com/jeanluyac-sketch/antigravity-computer-use windows-computer-use-mcp
```

No Claude Code:

```powershell
claude mcp add windows-computer-use -- uvx --from git+https://github.com/jeanluyac-sketch/antigravity-computer-use windows-computer-use-mcp
```

Configuração dos outros clientes, lista de ferramentas e fluxo recomendado: veja o [README em inglês](../README.md).

## Contribuir

Contribuições em português são bem-vindas, inclusive em docs e traduções. Veja [CONTRIBUTING.md](../CONTRIBUTING.md).
