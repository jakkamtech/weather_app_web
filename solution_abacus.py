import requests
import json
import os


api_key = os.getenv("ABACUS_API_KEY")
if not api_key:
  print("ERROR: ABACUS_API_KEY environment variable is not set.")
  exit(1)

url = "https://routellm.abacus.ai/v1/chat/completions"
headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
stream = False
payload = {
  "model": "gpt-5",
  "messages": [
    {
      "role": "user",
      "content": "What is the meaning of life?"
    }
  ],
  "stream": stream
}
try:
    if stream:
        response = requests.post(url, headers=headers, data=json.dumps(payload), stream=True)
        if response.status_code != 200:
            print(f"Error: {response.status_code} - {response.text}")
        for line in response.iter_lines():
            if line:
                line = line.decode("utf-8")
                if line.startswith("data: "):
                    line = line[6:]
                    if line == "[DONE]":
                        break
                    chunk = json.loads(line)
                    if chunk["choices"][0].get("delta"):
                        print(chunk["choices"][0]["delta"]["content"])
    else:
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        if response.status_code != 200:
            print(f"Error: {response.status_code} - {response.text}")
        else:
          # Print only the assistant's message content
          print(response.json()["choices"][0]["message"]["content"])
except Exception as e:
    print(f"Exception occurred: {e}")