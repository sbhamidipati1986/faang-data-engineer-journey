from flask import Flask
import socket
import os
import redis

app = Flask(__name__)

r = redis.Redis(
    host="redis",
    port=6379,
    decode_responses=True
)

@app.route("/")
def home():
    hostname = socket.gethostname()
    replica_name = os.environ.get("REPLICA_NAME", hostname)

    visits = r.incr("total_visits")

    return f"Response from {replica_name}, container hostname={hostname}, total_visits={visits}\n"

@app.route("/health")
def health():
    return "OK\n", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
