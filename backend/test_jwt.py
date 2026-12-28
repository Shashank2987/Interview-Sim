import requests

url = "http://127.0.0.1:5000/api/auth/me"

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmcmVzaCI6ZmFsc2UsImlhdCI6MTc5ODQ3NTc2NywianRpIjoiNmI5NGJjZjEtZDYwMS00MGM5LWJhMjItYmVmZjQ2MjM2ZDI2IiwidHlwZSI6ImFjY2VzcyIsInN1YiI6IjEiLCJuYmYiOjE3OTg0NzU3NjcsImNzcmYiOiJmMDI0ZTdiNS01YWZkLTQyNzEtODliZi04ODYxZjE0NzYzYWIiLCJleHAiOjE3OTg0NzY2Njd9.BBN69sycIsknFv5i7tXQaYJMc4zmN21l4GhWCmpeux0"

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.json())