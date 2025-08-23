from flask import Flask, render_template, request, redirect, url_for
import json, os

app = Flask(__name__)

USERS_FILE = "users.json"

# load users
def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)

# save users
def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        users = load_users()

        if username in users:
            return "<h2 style='color:red; text-align:center;'>User already exists ❌</h2>"

        users[username] = password
        save_users(users)

        return redirect(url_for('login'))

    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        users = load_users()
        if username in users and users[username] == password:
            return render_template('welcome.html', username=username)
        else:
            return "<h2 style='color:red; text-align:center;'>Invalid credentials ❌</h2>"

    return render_template('login.html')

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000, debug=True)