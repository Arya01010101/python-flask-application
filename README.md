<<<<<<< HEAD
# Employee Portal

A small Flask application used to demonstrate automated pull-request evaluation and browser-based UI testing.

## Features

- Login page with required-field validation and invalid-credential feedback.
- Session-based demo login.
- Protected dashboard and profile pages.
- Employee summary and profile details.
- Logout clears the session.
- `/health` readiness endpoint for CI pipelines.

## Requirements

- Python 3.11+
- pip

## Run on Windows

Open Command Prompt in this directory:

```bat
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

Check readiness at http://127.0.0.1:5000/health.

## Demo credentials

- Username: `employee`
- Password: `Employee@123`

These credentials are for local demonstration only. Do not use them for a real service.

## Configuration

The application supports these environment variables:

| Variable | Default | Purpose |
|---|---|---|
| `PORTAL_SECRET_KEY` | Local demo value | Flask session signing key |
| `PORTAL_USERNAME` | `employee` | Demo username |
| `PORTAL_PASSWORD` | `Employee@123` | Demo password |
| `HOST` | `127.0.0.1` | Bind address |
| `PORT` | `5000` | HTTP port |

For Jenkins, set a unique `PORTAL_SECRET_KEY` in the job environment and keep the application bound to localhost unless a different network arrangement is deliberately configured.

## Important security note

This is a teaching/demo application. It uses a single configurable demo account and does not implement production-grade user storage, password hashing, CSRF protection, account lockout, or a production web server. Do not expose it to the public internet or use real employee data.
=======
# python-flask-application
Simple flask application for PULL REQUEST evaluation
>>>>>>> 5838d1075a786a804bdbdcf4add2e128b182b3c0
