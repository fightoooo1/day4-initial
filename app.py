from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "Day 4 CI/CD is LIVE"

app.run(host="0.0.0.0", port=8080)
