from flask import flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World! This is our house price prediction app"

@app.route("/about")
def about():
    return "About Us Page - Modified by Team Member 3"

@app.route("/login")
def login():
    return "Login page - Team Member 1"

if __name__ == "__main__":
    app.run(debug=True, port=5000)
