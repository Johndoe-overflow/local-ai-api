import httpx
import subprocess

win_ip = subprocess.check_output(
    "ip route | awk '/default/ {print $3}'",
    shell=True,
    text=True
).strip()

url = f"http://{win_ip}:11434/api/generate"

response = httpx.post(
    url,
    json={
        "model": "llama3.2:1b",
        "prompt": "Explain Python in simple words.",
        "stream": False
    },
    timeout=120
)

print(response.json()["response"])
