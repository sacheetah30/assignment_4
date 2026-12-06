import os
import socket
from datetime import datetime

from flask import Flask

app = Flask(__name__)

VERSION = "v1.0.0"
LOG_DIR = os.environ.get("LOG_DIR", "/data")


@app.route("/")
def index():
    host = socket.gethostname()
    # Append one line per request. This file lives on the mounted volume (Part 2).
    os.makedirs(LOG_DIR, exist_ok=True)
    with open(os.path.join(LOG_DIR, "visits.log"), "a") as f:
        f.write(f"{datetime.now().isoformat()} served by {host} ({VERSION})\n")
    return (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        "<title>Assignment 4</title></head><body>"
        f"<h1>Assignment 4 — Version: {VERSION}</h1>"
        f"<p>Container hostname: {host}</p>"
        "</body></html>"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
