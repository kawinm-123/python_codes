import json
import os
from dotenv import load_dotenv
import requests
load_dotenv()
api_key = os.getenv("API_KEY")
base_url = "https://httpbin.org"
try:
  response = requests.get(
      base_url + "/headers", headers={"X-API-Key": api_key}, timeout=5
  )
  response.raise_for_status()
  data = response.json()
  received_key = data.get("headers", {}).get("X-Api-Key")
  print(f"Server received key: {received_key}")
  with open("result.json", "w") as f:
    json.dump({"received_key": received_key}, f, indent=4)
except requests.exceptions.Timeout:
  print("Request timed out after 5 seconds")
except requests.exceptions.ConnectionError:
  print("Connection error occurred")
except requests.exceptions.HTTPError as e:
  print(f"HTTP error occurred: {e}")
try:
  requests.get(base_url + "/delay/10", timeout=3)
except requests.exceptions.Timeout:
  print("Timeout after 3 seconds: please try again")
except requests.exceptions.ConnectionError:
  print("Connection error occurred")
try:
  response = requests.get(base_url + "/status/500", timeout=5)
  response.raise_for_status()
except requests.exceptions.HTTPError as e:
  if e.response is not None and e.response.status_code == 500:
    print("Server error 500 handled")
  else:
    print(f"HTTP error: {e}")
except requests.exceptions.Timeout:
  print("Request timed out after 5 seconds")
except requests.exceptions.ConnectionError:
  print("Connection error occurred")

