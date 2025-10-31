# Use the webapp implemented under src/webapp as the canonical Flask app
try:
    # src.webapp.app defines `app` as the Flask application instance
    from src.webapp.app import app
except Exception:
    # Fallback to the legacy factory if present (for backward compatibility)
    from app import create_app
    app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
