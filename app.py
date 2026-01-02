from flask import Flask, jsonify
import os

def create_app():
    app = Flask(__name__)

    @app.route("/", methods=["GET"])
    def hello():
        return jsonify(
            message="Hello, World!",
            status="success"
        ), 200

    return app


app = create_app()

if __name__ == "__main__":
    # Only for local development
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )

