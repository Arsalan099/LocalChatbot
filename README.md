# LocalChatbot (FastAPI + Ollama)

This project is a tiny FastAPI web UI that sends your messages to a local Ollama model (`llama3.2:1b`) via Ollama’s Chat API (`http://localhost:11434/api/chat`).

## Prerequisites

- macOS + Homebrew
- Python 3.10+ (recommended: 3.11+)
- Ollama

## 1) Install and set up Ollama

Install Ollama:

```bash
brew install ollama
```

Start the Ollama server (leave this running):

```bash
ollama serve
```

Download/run the model once (this also downloads it if needed):

```bash
ollama run llama3.2:1b
```

You can now chat with it in the terminal, for example:

```text
>> What is the capital of Delhi?
```

Type `/bye` to exit the Ollama chat.

Useful Ollama commands:

```bash
ollama list              # see downloaded models
ollama rm llama3.2:1b    # delete a model
ollama pull llama3.2:3b  # download without running
ollama show llama3.2:1b  # see model details
```

Ollama runs at:

- `http://localhost:11434` (Ollama server)

## 2) Install Python dependencies

From the repo root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install fastapi uvicorn requests python-multipart
```

## 3) Run the FastAPI app

From the repo root:

```bash
uvicorn src.main:app --reload --host 127.0.0.1 --port 8000
```

Then open:

- `http://127.0.0.1:8000/` (the chat UI)

## Notes / troubleshooting

- **If you see connection errors to Ollama**: make sure `ollama serve` is running and reachable at `http://localhost:11434`.
- **Model name**: the FastAPI app is currently configured to use `llama3.2:1b` (see `MODEL` in `src/main.py`).

