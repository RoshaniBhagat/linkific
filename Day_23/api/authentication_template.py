import requests
from requests.auth import HTTPBasicAuth

# Test credentials
username = "user"
password = "passwd"

url = "https://httpbin.org/basic-auth/user/passwd"

try:
    response = requests.get(
        url,
        auth=HTTPBasicAuth(username, password),
        timeout=10
    )

    response.raise_for_status()

    print("Status Code:", response.status_code)
    print("Response:")
    print(response.json())

except requests.exceptions.RequestException as e:
    print("Error:", e)