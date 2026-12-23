"""POST request: send JSON to an API and read the created resource."""

import requests

URL = "https://jsonplaceholder.typicode.com/posts"


def create_post() -> None:
    payload = {"title": "foo", "body": "bar", "userId": 1}

    # `json=` converts the dictionary to JSON and sets the Content-Type header.
    response = requests.post(URL, json=payload, timeout=10)

    print("Status code:", response.status_code)
    print("Data:", response.json())


if __name__ == "__main__":
    create_post()
