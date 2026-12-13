from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Hello! GitHub Actions CI/CD is working!",
        "status": "success",
        "environment": "AWS EC2"
    })

@app.route("/health")
def health():
    return jsonify({
        "health": "OK"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
