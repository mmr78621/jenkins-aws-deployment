from flask import Flask
import socket
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "message": "Hello from AWS EC2!",
        "hostname": socket.gethostname(),
        "status": "Running",
        "timestamp": str(datetime.datetime.now())
    }

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)