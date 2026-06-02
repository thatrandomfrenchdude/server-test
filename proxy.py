from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
import httpx

app = FastAPI()

OLLAMA_URL = "http://localhost:11434"
MODEL = "gemma3:27b"


@app.api_route("/{path:path}", methods=["GET", "POST"])
async def proxy(path: str, request: Request):
    url = f"{OLLAMA_URL}/{path}"
    body = await request.json() if request.method == "POST" else None

    if body and "model" not in body:
        body["model"] = MODEL

    client = httpx.AsyncClient(timeout=None)
    resp = await client.send(
        client.build_request(request.method, url, json=body),
        stream=True,
    )

    return StreamingResponse(
        resp.aiter_bytes(),
        status_code=resp.status_code,
        media_type=resp.headers.get("content-type", "application/json"),
        background=None,
    )
