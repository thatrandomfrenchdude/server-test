# Ollama Proxy

A minimal FastAPI proxy that forwards requests to a local Ollama instance, defaulting to `gemma3:27b`.

## Requirements

- Python 3.8+
- [Ollama](https://ollama.com) running locally with `gemma3:27b` pulled

## Setup

```bash
pip install fastapi httpx uvicorn
```

Pull the model in Ollama if you haven't already:

```bash
ollama pull gemma3:27b
```

## Run

```bash
uvicorn proxy:app --host 0.0.0.0 --port 5000
```

The proxy will be reachable from other machines at `http://<your-ip>:5000`.

## Usage

Send requests exactly as you would to Ollama. The proxy forwards them and injects `"model": "gemma3:27b"` if no model is specified.

```bash
curl http://<your-ip>:5000/api/generate \
  -d '{"prompt": "Hello"}'
```

To override the model, include it in the request body:

```bash
curl http://<your-ip>:5000/api/generate \
  -d '{"model": "llama3", "prompt": "Hello"}'
```
