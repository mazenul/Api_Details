"""Authorization: send a bearer token in the request headers.

Set API_URL and API_TOKEN in your environment. Never write a real token in the code.
"""

import os

import requests

API_URL = os.environ.get("API_URL", "")
API_TOKEN = os.environ.get("API_TOKEN", "")


def get_protected_resource(url: str, token: str) -> None:
    headers = {"Authorization": f"Bearer {token}"}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.Timeout:
        print("Request timed out")
        return
    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
        return

    print("Status code:", response.status_code)
    print("URL:", response.url)
    try:
        print("Data:", response.json())
    except ValueError:
        print("Response is not in JSON format")


if __name__ == "__main__":
    if not API_URL or not API_TOKEN:
        raise SystemExit("Set API_URL and API_TOKEN first (see the README).")
    get_protected_resource(API_URL, API_TOKEN)
