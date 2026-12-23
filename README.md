# API Details

Short Python examples that show how to work with REST APIs using the [requests](https://requests.readthedocs.io/) library.

## Examples

| File | What it shows |
| --- | --- |
| [`get_request.py`](examples/get_request.py) | Reading data and sending query parameters |
| [`post_request.py`](examples/post_request.py) | Sending JSON to create a resource |
| [`authorization.py`](examples/authorization.py) | Sending a bearer token in the request headers |
| [`error_handling.py`](examples/error_handling.py) | Handling timeouts, HTTP errors and connection problems |

## Run it

You need Python 3.11 or newer.

With [uv](https://docs.astral.sh/uv/):

```bash
uv sync
uv run examples/get_request.py
```

With pip:

```bash
pip install requests
python examples/get_request.py
```

The authorization example reads the address and token from your environment, so a real token never ends up in the code:

```bash
export API_URL="https://api.example.com/me"
export API_TOKEN="your-token"
python examples/authorization.py
```

On Windows PowerShell, use `$env:API_URL = "..."` instead of `export`.

## Key ideas

- **Always set a timeout.** Without one, a request can wait forever.
- **Call `raise_for_status()`.** Otherwise a 404 or 500 answer looks like a success.
- **Catch `RequestException`.** It covers connection errors, timeouts and HTTP errors.
- **Keep tokens out of the code.** Use environment variables.

The examples use public test services (JSONPlaceholder, ReqRes and httpbin). These can change their rules, and ReqRes may ask for an API key.

## Changes

See [CHANGELOG.md](CHANGELOG.md) for what changed and why.

## License

[MIT](LICENSE)
