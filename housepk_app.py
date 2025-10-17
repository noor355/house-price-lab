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
    return "This is the login page - added by feature branch"

if __name__ == "__main__":
    app.run(debug=True, port=5000)
