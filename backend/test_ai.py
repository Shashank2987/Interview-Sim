
import requests

url = "http://127.0.0.1:5000/api/test-ai"

data = {
    "prompt": """
    Generate one intermediate-level C++ OOP interview question.

    Include:
    1. Actual interview question
    2. Difficulty
    3. Topic
    4. Expected answer concepts
    """
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())
