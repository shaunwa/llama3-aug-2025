import requests
import json

conversation = []

while True:
    next_prompt = input('MY SIMPLE CHAT >>>')

    conversation.append({"role": "user", "content": next_prompt})

    response = requests.post('http://localhost:11434/api/chat', json={
        "model": "llama3.2",
        "messages": conversation,
        "stream": True,
    })

    for line in response.iter_lines(decode_unicode=True):
        if not line:
            continue
        try:
            obj = json.loads(line)
            print(obj["message"]["content"])
        except json.JSONDecodeError:
            print("Error decoding...")
            continue
