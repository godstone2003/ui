from flask import Flask, jsonify
import socket
import logging
logging.basicConfig(level=logging.INFO)
print("hi")

app = Flask(__name__)

@app.route("/")
def home():
    logging.info("Service request received")
    return jsonify({
        "service": "golden-path-service",
        "status": "running",
        "hostname": socket.gethostname()
    })

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
