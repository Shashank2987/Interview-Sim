import requests

base_url = "http://127.0.0.1:5000"

# STEP 1: LOGIN
login_data = {
    "email": "rahul@example.com",
    "password": "Rahul@123"
}

login_response = requests.post(
    base_url + "/api/auth/login",
    json=login_data
)

print("LOGIN:", login_response.status_code)

token = login_response.json()["access_token"]

headers = {
    "Authorization": f"Bearer {token}"
}

# STEP 2: ACCESS PROTECTED ROUTE
me_response = requests.get(
    base_url + "/api/auth/me",
    headers=headers
)

print("BEFORE LOGOUT:", me_response.status_code)

# STEP 3: LOGOUT
logout_response = requests.post(
    base_url + "/api/auth/logout",
    headers=headers
)

print("LOGOUT:", logout_response.status_code)
print("MESSAGE:", logout_response.json())

# STEP 4: TRY ACCESSING AGAIN
after_response = requests.get(
    base_url + "/api/auth/me",
    headers=headers
)

print("AFTER LOGOUT:", after_response.status_code)
print("RESPONSE:", after_response.json())