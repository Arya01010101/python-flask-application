import os
from functools import wraps

from flask import Flask, flash, jsonify, redirect, render_template, request, session, url_for

app = Flask(__name__)

# For local demonstration only. Set PORTAL_SECRET_KEY in Jenkins or your shell
# before exposing this application beyond localhost.
app.config.update(
    SECRET_KEY=os.environ.get("PORTAL_SECRET_KEY", "local-demo-secret-change-me"),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)

DEMO_USERNAME = os.environ.get("PORTAL_USERNAME", "employee")
DEMO_PASSWORD = os.environ.get("PORTAL_PASSWORD", "Employee@123")

EMPLOYEE = {
    "name": "Alex Morgan",
    "email": "alex.morgan@example.com",
    "department": "Engineering",
    "designation": "Software Engineer",
    "employee_id": "EMP-1001",
}


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "username" not in session:
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)
    return wrapped_view


@app.get("/health")
def health():
    """Readiness endpoint for Jenkins; does not require authentication."""
    return jsonify(status="ok", application="employee-portal"), 200


@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if "username" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Please enter both username and password.", "error")
            return render_template("login.html", username=username), 400

        if username == DEMO_USERNAME and password == DEMO_PASSWORD:
            session.clear()
            session["username"] = username
            destination = request.args.get("next", "")
            if destination.startswith("/") and not destination.startswith("//"):
                return redirect(destination)
            return redirect(url_for("dashboard"))

        flash("Invalid username or password. Please try again.", "error")
        return render_template("login.html", username=username), 401

    return render_template("login.html", username="")


@app.get("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", employee=EMPLOYEE)


@app.get("/profile")
@login_required
def profile():
    return render_template("profile.html", employee=EMPLOYEE)


@app.get("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    app.run(host=host, port=port, debug=False)
