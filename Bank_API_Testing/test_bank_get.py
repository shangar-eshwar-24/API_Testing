import requests

url = "http://127.0.0.1:5001/api/accounts/101/balance"

headers = {
    "Authorization": "Bearer demo-token-123"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:
    data = response.json()

    print("Account ID:", data["account_id"])
    print("Balance:", data["balance"])
    print("Currency:", data["currency"])

    assert data["balance"] == 50000
    print("BALANCE API TEST PASSED")
else:
    print("BALANCE API TEST FAILED")

