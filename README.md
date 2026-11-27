# RZXXY AI Agent

A beginner-friendly Python AI agent powered by the OpenAI Responses API. It can chat, remember recent conversations locally, and call a safe calculator tool.

## Features

- Chat with an OpenAI model using the Responses API.
- Function calling with a built-in arithmetic calculator.
- Local conversation history stored in `data/history.json`.
- API keys loaded from environment variables (never commit your real `.env` file).
- Unit tests for calculator behavior.
- Simple terminal commands: `/help`, `/clear`, and `/exit`.

## Requirements

- Python 3.11 or newer
- An OpenAI API key with API access and available billing/credits

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ryzxxy8/my-first-ai-project.git
cd my-first-ai-project
```

### 2. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure your API key

Copy `.env.example` to `.env`, then replace the placeholder with your own key.

macOS / Linux:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Edit `.env`:

```env
OPENAI_API_KEY=your_real_api_key_here
OPENAI_MODEL=gpt-6.2-sol
```

Keep `.env` private. It is excluded by `.gitignore`. Never paste your API key into source code, chat messages, or a public GitHub commit.

### 5. Start the agent

```bash
python main.py
```

Try asking:

- `မင်္ဂလာပါ၊ မင်းဘာလုပ်နိုင်လဲ။`
- `Calculate (125 + 75) * 4`
- `Explain what an AI agent is.`

## Commands

| Command | Action |
| --- | --- |
| `/help` | Show available commands |
| `/clear` | Delete local conversation history |
| `/exit` | Quit the agent |

## Run tests

```bash
pytest
```

Run lint checks:

```bash
ruff check .
```

## Project structure

```text
my-first-ai-project/
├── main.py
├── src/
│   ├── __init__.py
│   ├── agent.py
│   └── tools.py
├── tests/
│   └── test_tools.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## How it works

1. `main.py` reads terminal input.
2. `src/agent.py` sends the conversation to the OpenAI Responses API.
3. If the model requests the calculator, the agent validates and executes the tool locally.
4. The tool result is sent back to the model so it can write the final answer.
5. Recent user and assistant messages are saved locally in `data/history.json`.

The calculator only accepts basic arithmetic syntax. It does not execute arbitrary Python code.

## Current limitations

- This first version is a terminal application, not a hosted website or mobile app.
- The calculator is the only local tool.
- Conversation history is stored on the device where the program runs.
- API usage may incur charges according to your OpenAI API account and model pricing.

## Next ideas

- Add more carefully permissioned tools.
- Add a web interface.
- Add user-configurable memory.
- Add streaming responses and structured logs.
- Add explicit approval before tools perform external or destructive actions.

## License

No license has been selected yet. Add a LICENSE file before granting reuse permissions.
