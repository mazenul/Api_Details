# Changelog

All notable changes to this project are recorded here, newest first.

## 2026-12-24: professional update

Each example is easy to find, and no token has to be written in the code.

### Added

- README with setup steps and key ideas
- MIT license and `.gitignore`
- Timeouts on the GET and POST requests

### Changed

- The nested `Api_Details/` folder is gone: project files are at the top level and the examples are in `examples/`
- `GET.py` is now `get_request.py`, `POST.py` is `post_request.py`, `Authorization.py` is `authorization.py`, `ERROR_HANDEL.py` is `error_handling.py`
- The authorization example reads `API_URL` and `API_TOKEN` from the environment

### Fixed

- The second GET example printed the first example's data

### Removed

- `main.py`, an unused placeholder

### Still open

- The examples were not run after this update, only checked for syntax errors

---

## How to use this file

Add a new section at the top for each update, with the date and a short list under **Added**, **Changed**, **Fixed** or **Removed**.
