from flask import jsonify
from app import create_app

app = create_app()

@app.route("/")
def root():
    return jsonify({
        "message": "Welcome to Books REST API",
        "use": "/api/health"
    }), 200

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
