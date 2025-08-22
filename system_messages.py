import requests
import json

with open('company_policy.txt', 'r') as file:
    policy = file.read()
    conversation = [{"role": "system", "content": f"Your job is to answer questions about our company's AI use policy as accurately as possible. Here is the policy document: '''{policy}'''"}]

while True:
    next_prompt = input('MY SIMPLE CHAT >>> ')

    conversation.append({"role": "user", "content": next_prompt})

    response = requests.post('http://localhost:11434/api/chat', json={
        "model": "llama3.2",
        "messages": conversation,
        "stream": False,
    })

    response_obj = response.json()
    response_text = response_obj["message"]["content"]

    print(f"Reponse: {response_text}")

    conversation.append({"role": "assistant", "content": response_text})
