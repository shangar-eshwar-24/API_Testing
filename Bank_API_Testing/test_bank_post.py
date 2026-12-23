import requests

url = "http://127.0.0.1:5001/api/beneficiaries"

headers = {
    "Authorization": "Bearer demo-token-123"
}

accounts = {
    "account_number": 101,
    "name": "Eshwar"
}

response = requests.post(url, headers=headers, json=accounts)

print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 201:
    data = response.json()

    print("Account Number:", data["account_number"])
    print("ID:", data["id"])
    print("Name:", data["name"])

    print("POST API TEST PASSED")
else:
    print("POST API TEST FAILED")

