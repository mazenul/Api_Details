"""GET requests: read a single resource, then send query parameters."""

import requests

POST_URL = "https://jsonplaceholder.typicode.com/posts/1"
USERS_URL = "https://reqres.in/api/users"


def get_single_post() -> None:
    response = requests.get(POST_URL, timeout=10)
    print("Status code:", response.status_code)
    print("Content type:", response.headers.get("Content-Type"))

    data = response.json()
    print("Data:", data)
    print("Title:", data["title"])
    print("Body:", data["body"])


def get_users_page(page: int) -> None:
    # `params` is added to the address for you: .../users?page=2
    response = requests.get(USERS_URL, params={"page": page}, timeout=10)
    response.raise_for_status()
    print("Status code:", response.status_code)
    print("Final URL:", response.url)

    for value in response.json().values():
        print(value)


if __name__ == "__main__":
    get_single_post()
    get_users_page(page=2)
