from flask import flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World! This is our house price prediction app"

@app.route("/about")
def about():
<<<<<<< HEAD
    return "About Us - Combined version from both branches"
>>>>>>> feature-contact

@app.route("/login")
def login():
    return "Login page - Team Member 1"

if __name__ == "__main__":
    app.run(debug=True, port=5000)
