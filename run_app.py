from src.webapp.app import app

if __name__ == '__main__':
    # Run without the reloader so the process stays single and predictable
    app.run(host='0.0.0.0', port=5000, debug=False)
