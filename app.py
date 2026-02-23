import logging
import os

from flask import Flask, jsonify


def create_app() -> Flask:
    app = Flask(__name__)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    @app.after_request
    def add_security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        return response

    @app.get("/")
    def home():
        return jsonify(
            {
                "project": "Day 67 - Python Cloud Deployment",
                "status": "running",
                "environment": os.getenv("APP_ENV", "development"),
            }
        )

    @app.get("/health")
    def health_check():
        return jsonify({"ok": True}), 200

    return app


app = create_app()


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
