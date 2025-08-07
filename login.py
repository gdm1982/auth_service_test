import requests

url = 'http://localhost:8000/token'
data = { 'username': 'testuser0', 'password': '12345678' }
response = requests.post(url, data=data)
print(response.text)
