from routes import app
from functions.admin import initialize_pass

initialize_pass()

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)