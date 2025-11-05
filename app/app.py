# app/app.py
from flask import Flask, jsonify
import redis
import os
import socket
import logging

# --- logging to file in /var/log/app.log ---
logging.basicConfig(
    filename="/var/log/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

REDIS_HOST = os.getenv("REDIS_HOST", "redis-service")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

app = Flask(__name__)
r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0, decode_responses=True)

@app.route("/")
def index():
    try:
        count = r.incr("counter")
        logging.info(f"Request served by {socket.gethostname()}, new count={count}")
    except Exception as e:
        logging.error(f"Redis error: {e}")
        return jsonify({"error": "cannot reach redis", "details": str(e)}), 500

    return jsonify({
        "hostname": socket.gethostname(),
        "count": int(count)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
