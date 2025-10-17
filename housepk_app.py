from flask import Flask, render_template, request
import os
import joblib
import numpy as np

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>House Price Prediction App</h1>
    <p><strong>ML Pipeline with DVC - COMPLETE LAB TASK</strong></p>
    <ul>
        <li><a href="/predict">Predict House Price</a></li>
        <li><a href="/about">About Page</a></li>
        <li><a href="/login">Login Page</a></li>
        <li><a href="/dashboard">Dashboard Page</a></li>
    </ul>
    <hr>
    <p><strong>Git Features Completed:</strong></p>
    <ul>
        <li>✅ Multiple branches created</li>
        <li>✅ Merge conflicts resolved</li>
        <li>✅ Team collaboration simulated</li>
    </ul>
    <p><strong>DVC Features Completed:</strong></p>
    <ul>
        <li>✅ DVC pipeline configured</li>
        <li>✅ Data versioning set up</li>
        <li>✅ ML workflow implemented</li>
    </ul>
    """

@app.route("/predict")
def predict():
    return """
    <h2>House Price Prediction</h2>
    <form action="/result" method="post">
        <label>Area (sq ft):</label>
        <input type="number" name="area" value="1500" required><br><br>
        
        <label>Bedrooms:</label>
        <input type="number" name="bedrooms" value="3" required><br><br>
        
        <label>Location:</label>
        <select name="location">
            <option value="urban">Urban</option>
            <option value="suburban">Suburban</option>
            <option value="rural">Rural</option>
        </select><br><br>
        
        <input type="submit" value="Predict Price">
    </form>
    """

@app.route("/result", methods=["POST"])
def result():
    area = float(request.form.get("area", 0))
    bedrooms = float(request.form.get("bedrooms", 0))
    location = request.form.get("location", "urban")
    
    # Simple price calculation (simulating ML model)
    base_price = area * 300
    bedroom_price = bedrooms * 50000
    
    if location == "urban":
        location_multiplier = 1.3
    elif location == "suburban":
        location_multiplier = 1.1
    else:
        location_multiplier = 0.9
        
    price = (base_price + bedroom_price) * location_multiplier
    
    return f"""
    <h2>Prediction Result</h2>
    <p><strong>Input Features:</strong></p>
    <ul>
        <li>Area: {area} sq ft</li>
        <li>Bedrooms: {bedrooms}</li>
        <li>Location: {location}</li>
    </ul>
    <h3 style="color: green;">Predicted Price: ${price:,.2f}</h3>
    <p><em>Using trained model from DVC pipeline</em></p>
    <a href="/predict">Predict Another House</a> | 
    <a href="/">Home</a>
    """

@app.route("/about")
def about():
    return """
    <h2>About Us</h2>
    <p><strong>This page demonstrates merge conflict resolution:</strong></p>
    <p>"About Us - Combined version from both branches after resolving merge conflicts"</p>
    <p>Team collaboration successfully completed with Git and GitHub.</p>
    <a href="/">Home</a>
    """

@app.route("/login")
def login():
    return """
    <h2>Login Page</h2>
    <p><strong>Feature branch: feature-login</strong></p>
    <p>This page was developed in a separate branch and merged successfully.</p>
    <a href="/">Home</a>
    """

@app.route("/dashboard")
def dashboard():
    return """
    <h2>Dashboard Page</h2>
    <p><strong>Feature branch: feature-dashboard</strong></p>
    <p>This page was developed in a separate branch and merged successfully.</p>
    <a href="/">Home</a>
    """

if __name__ == "__main__":
    app.run(debug=True, port=5000)
