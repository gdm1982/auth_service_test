import requests

url = 'http://localhost:8000/register'
headers = {'Content-type': 'application/json'}
data = '{"username": "testuser", "password": "12345678"}'
response = requests.post(url, headers=headers, data=data)
print(response.status_code)
print(response.text)