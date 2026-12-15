# Employee Portal

A small Flask application used to demonstrate automated pull-request evaluation and browser-based UI testing with Jenkins, Pytest, and Playwright.

## Features

- Login page with required-field validation and invalid-credential feedback.
- Session-based demo login.
- Protected dashboard and profile pages.
- Employee summary and profile details.
- Dashboard and profile navigation.
- Logout clears the session.
- Health-check endpoint for automated application monitoring.
- Automated browser-based evaluation through Playwright.

## Technology Stack

- **Language:** Python 3.11
- **Web Framework:** Flask
- **UI Testing:** Playwright
- **Test Framework:** Pytest
- **CI/CD:** Jenkins
- **Source Control:** Git and GitHub

## Project Structure

```text
python-flask-application/
│
├── app.py
├── config.json
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   └── profile.html
│
└── static/
    └── style.css
```

## Prerequisites

Install the following software before running the application:

- Python 3.11 or later
- Git
- Visual Studio Code (recommended)

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Arya01010101/python-flask-application.git
```

### 2. Navigate to the project directory

```powershell
cd python-flask-application
```

### 3. Create a Python virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## Run the Application

Start the Flask application:

```powershell
python app.py
```

By default, the application is available at:

```text
http://127.0.0.1:5000
```

## Demo Login Credentials

The application includes a configurable demo account.

| Field | Default Value |
|---|---|
| Username | `employee` |
| Password | `Employee@123` |

Use these credentials to explore the employee portal.

## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Login page |
| `/dashboard` | Protected employee dashboard |
| `/profile` | Employee profile page |
| `/logout` | Logout and clear the session |
| `/health` | Application health check |

The health endpoint returns a JSON response indicating whether the application is running.

Example:

```json
{
  "status": "ok",
  "application": "employee-portal"
}
```

## Configuration

The application supports configurable settings through its application configuration.

| Setting | Default Value | Description |
|---|---|---|
| `PORTAL_USERNAME` | `employee` | Demo username |
| `PORTAL_PASSWORD` | `Employee@123` | Demo password |
| `HOST` | `127.0.0.1` | Bind address |
| `PORT` | `5000` | HTTP port |
| `PORTAL_SECRET_KEY` | Configure securely | Flask session signing key |

For Jenkins, set a unique `PORTAL_SECRET_KEY` in the job environment and keep the application bound to localhost unless a different network arrangement is deliberately configured.

## Automated Evaluation

This application is evaluated using a separate trusted repository:

```text
python-application-evaluator
```

The evaluation workflow is:

1. A developer creates a feature branch.
2. The developer pushes changes to GitHub.
3. A Pull Request is created against `main`.
4. Jenkins detects the Pull Request.
5. Jenkins checks out the application revision under review.
6. Jenkins checks out the trusted evaluator repository.
7. The evaluator starts the Flask application.
8. Playwright executes browser-based UI tests.
9. Pytest results are converted into an evaluation score.
10. JSON and HTML evaluation reports are generated.
11. Jenkins publishes the build status to GitHub.

The evaluation threshold is **70/100**.

A score of 70 or above is considered a passing evaluation.

## Continuous Integration

The repository contains a `Jenkinsfile` used by the Jenkins Multibranch Pipeline.

Jenkins evaluates application revisions using a dedicated Windows build agent.

The evaluator repository is maintained separately so that application changes do not directly modify the trusted evaluation logic.

## Important Security Note

This is a teaching/demo application. It uses a single configurable demo account and does not implement production-grade user storage, password hashing, CSRF protection, account lockout, or a production web server.

Do not expose it to the public internet or use real employee data.

Never commit passwords, API tokens, private keys, or other sensitive credentials to GitHub.

## Purpose of This Project

The purpose of this project is to demonstrate an automated code evaluation and pull-request approval workflow using GitHub, Jenkins, Flask, Pytest, and Playwright.

It is intended for learning and demonstrating CI/CD automation, browser-based testing, reproducible evaluations, and GitHub pull-request quality checks.
Second fresh test of Jenkins evaluation and GitHub Auto-merge.