import requests
import json

response = requests.post('http://localhost:11434/api/chat', json={
    "model": "llama3.2",
    "messages": [{"role": "user", "content": "Tell me a joke"}],
    "stream": False,
})

print(response.json())