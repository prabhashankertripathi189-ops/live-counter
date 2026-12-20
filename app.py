from flask import Flask
import redis

app = Flask(__name__)
cache = redis.Redis(host='database', port=6379)

@app.route('/')
def hello():
    count = cache.incr('hits')
    return f"<h1>Live Page + Redis!</h1><h2>Views: {count}</h2>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
