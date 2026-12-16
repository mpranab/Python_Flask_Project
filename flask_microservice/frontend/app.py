from datetime import datetime

import requests
from flask import Flask, abort, redirect, render_template, request, url_for

BACKEND_URI = "http://127.0.0.1:5000"

app = Flask(__name__)


@app.route("/")
def home():
    current_time = datetime.now()
    return render_template("index.html", current_time=current_time)


@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username", "").strip()
    email = request.form.get("email", "").strip()
    if not username or not email:
        abort(400, description="Username and email are required.")

    try:
        response = requests.post(
            f"{BACKEND_URI}/submit",
            data={"username": username, "email": email},
            timeout=5,
        )
    except requests.RequestException:
        app.logger.exception("Unable to reach the backend.")
        abort(502, description="Unable to reach the registration backend.")

    if not response.ok:
        app.logger.error("Backend returned HTTP %s.", response.status_code)
        abort(502, description="The registration backend could not save the user.")

    return redirect(url_for("success", username=username, email=email))


@app.route("/success")
def success():
    username = request.args.get('username')
    email = request.args.get('email')
    return render_template(
        "success.html",
        username=username,
        email=email,
    )


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000, load_dotenv=False)