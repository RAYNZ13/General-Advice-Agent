import requests

r = requests.post("http://127.0.0.1:5000/chat", json={"message": "Hello"})
print(r.json())
