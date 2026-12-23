"""Error handling: timeouts, HTTP errors and connection problems."""

import requests

# This address waits three seconds before it answers.
# Lower the timeout below 3 to see the "timed out" message.
URL = "https://httpbin.org/delay/3"
TIMEOUT_SECONDS = 30


def fetch(url: str, timeout: float) -> None:
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()  # turns 4xx and 5xx answers into an exception
        print("Success:", response.json())
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.RequestException as error:
        print("Request failed:", error)


if __name__ == "__main__":
    fetch(URL, TIMEOUT_SECONDS)
