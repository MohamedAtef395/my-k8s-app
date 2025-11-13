from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def hello():
    message = os.getenv("APP_MESSAGE", "Hello from Kubernetes!")
    return f"<h2>{message}</h2>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
