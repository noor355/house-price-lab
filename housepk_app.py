from flask import flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World! This is our house price prediction app"

@app.route("/about")
def about():
    return "This is the about page"

@app.route("/login")
def login():
    return "Login page - Team Member 1"

@app.route("/dashboard")
def dashboard():
    return "Dashboard Page - Team Member 2"

if __name__ == "__main__":
    app.run(debug=True, port=5000)
