from flask import Flask, render_template, request, redirect, url_for
import subprocess

app = Flask(__name__)

# Hardcoded credentials (for learning/demo)
USERNAME = "admin"
PASSWORD = "admin123"


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USERNAME and password == PASSWORD:
            return redirect(url_for("scanner"))
        else:
            return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")


@app.route("/scanner")
def scanner():
    return render_template("scanner.html")


@app.route("/scan", methods=["POST"])
def scan():
    domain = request.form.get("domain")

    try:
        result = subprocess.check_output(
            ["python", "-m", "sslyze", domain],
            stderr=subprocess.STDOUT,
            text=True
        )
    except subprocess.CalledProcessError as e:
        result = e.output

    return render_template("scanner.html", result=result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
