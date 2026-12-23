import requests

url = "http://127.0.0.1:5000/api/auth/register"

data = {
    "name": "Rahul",
    "email": "rahul@example.com",
    "password": "Rahul@123"
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())