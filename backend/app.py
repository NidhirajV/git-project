import os
import requests
from flask import Flask, render_template, request

app = Flask(__name__)
BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:5000")


@app.route("/todo", methods=["GET", "POST"])
def todo():
    if request.method == "POST":
        payload = {
            "itemName": request.form.get("itemName", "").strip(),
            "itemDescription": request.form.get("itemDescription", "").strip(),
        }
        try:
            response = requests.post(
                f"{BACKEND_URL}/submittodoitem",
                json=payload,
                timeout=10,
            )
            if response.ok:
                return render_template("todo.html", message="To-Do item saved.")
            error_msg = response.json().get("error", "Failed to save item.")
            return render_template("todo.html", error=error_msg), response.status_code
        except requests.RequestException as exc:
            return render_template("todo.html", error=f"Request failed: {exc}"), 502

    return render_template("todo.html")


if __name__ == "__main__":
    app.run(port=5001, debug=True)
