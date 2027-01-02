import requests

page = requests.get("http://127.0.0.1:8000/shop", timeout=20)
print(page.status_code)
