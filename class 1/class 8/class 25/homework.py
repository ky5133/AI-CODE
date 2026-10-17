import requests, urllib.parse
from datetime import datetime

prompt = input("Enter prompt: ")
url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt)
r = requests.get(url, timeout=120)

if r.ok:
    name = f"generated_{datetime.now():%Y%m%d_%H%M%S}.png"
    with open(name, "wb") as f:
        f.write(r.content)
    print("Saved:", name)
else:
    print("Failed:", r.status_code)