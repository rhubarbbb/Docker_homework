import time
import requests

URL = "http://web_server:5000/"

print("Client script started. Waiting for server...", flush=True)
time.sleep(2)

while True:
	try:
		response = requests.get(URL)
		print(f"[INFO] Connected successfully! Server responded with: {response.json()}", flush=True)
	except Exception as e:
		print(f"[ERROR] Cannot connect to server. Reason: {e}", flush=True)
	time.sleep(5)

