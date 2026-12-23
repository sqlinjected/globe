import json
import urllib.request

URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:3b"


def ask(messages):
    data = json.dumps({"model": MODEL, "messages": messages, "stream": False}).encode()
    req = urllib.request.Request(URL, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as res:
        return json.load(res)["message"]["content"]


messages = []
while True:
    text = input("you: ").strip()
    if text in ("exit", "quit"):
        break
    if not text:
        continue
    messages.append({"role": "user", "content": text})
    reply = ask(messages)
    messages.append({"role": "assistant", "content": reply})
    print("globe:", reply)
