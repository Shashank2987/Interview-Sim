import requests

url = "http://127.0.0.1:5000/api/interview/start"

data = {
    "role": "C++ Developer",
    "experience": "Intermediate",
    "difficulty": "Medium",
    "interview_type": "Technical",
    "total_questions": 5
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)

print("\nINTERVIEW RESPONSE:\n")

print(response.json())
