import requests
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from pydantic import BaseModel

app = FastAPI()

history: list[dict] = []
OLLAMA = "http://localhost:11434/api/chat"
MODEL = "llama3.2:1b"


class Message(BaseModel):
    message: str


def _ask_ollama(user_text: str) -> str:
    history.append({"role": "user", "content": user_text})
    r = requests.post(
        OLLAMA, json={"model": MODEL, "messages": history, "stream": False}, timeout=300
    )
    r.raise_for_status()
    reply = r.json()["message"]["content"]
    history.append({"role": "assistant", "content": reply})
    return reply


@app.get("/", response_class=HTMLResponse)
def home():
    lines = []
    for t in history:
        who = "You" if t["role"] == "user" else "Bot"
        text = (
            str(t["content"])
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )
        lines.append(f"<p><b>{who}:</b> {text}</p>")
    transcript = "\n".join(lines) or "<p><i>No messages yet.</i></p>"
    return f"""<!doctype html>
<html><body style="font-family:Arial;max-width:800px;margin:40px auto">
{transcript}
<form method="post" action="/message">
  <input name="message" style="width:70%" autofocus autocomplete="off"/>
  <button type="submit">Send</button>
</form>
<form method="post" action="/clear" style="margin-top:8px">
  <button type="submit">Clear</button>
</form>
</body></html>"""


@app.post("/message")
def message(message: str = Form(...)):
    text = message.strip()
    if text:
        _ask_ollama(text)
    return RedirectResponse("/", status_code=303)


@app.post("/clear")
def clear():
    history.clear()
    return RedirectResponse("/", status_code=303)