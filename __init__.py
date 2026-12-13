import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session
from flask_session import Session
app = Flask(__name__)

app.config["SESSION_PERMANENT"] = False     # Sessions expire when the browser is closed
app.config["SESSION_TYPE"] = "filesystem"     # Store session data in files

# Initialize Flask-Session
Session(app)

@app.route('/')
def index():
    message = ''
    if session.get("message"):
        message = session["message"]
    
    return render_template('home.html', message = message)

# Display the login page
@app.route('/login', methods=['GET', 'POST']) 
def login(): 
    return render_template('login.html') 

# Process the login details and redirect to the main page
@app.route('/processLogin', methods=['GET', 'POST']) 
def processlogin(): 
    return redirect(url_for('index'))

# Process the signUp details and redirect to the main page
@app.route('/submitDetails', methods=['GET', 'POST']) 
def submit_details(): 
    return redirect(url_for('index')) 

# Display the sign up page
@app.route('/signUp', methods=['GET', 'POST']) 
def signUp():   
    return render_template('signUp.html')

if __name__ == "__main__":
  app.run(debug=True)
