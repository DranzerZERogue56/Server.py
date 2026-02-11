from flask import Flask, request, redirect, url_for
import json
import os

app = Flask(__name__)

FILE_PATH = "users.json"

# Ensure JSON file exists
if not os.path.exists(FILE_PATH):
    with open(FILE_PATH, "w") as f:
        json.dump([], f)


def load_users():
    with open(FILE_PATH, "r") as f:
        return json.load(f)


def save_users(users):
    with open(FILE_PATH, "w") as f:
        json.dump(users, f, indent=4)


# ---------------- ROUTES ----------------

@app.route("/")
def home():
    return """
    <h1>Home</h1>
    <a href='/about'>About</a><br>
    <a href='/contact'>Contact</a><br>
    <a href='/login'>Login</a><br>
    <a href='/signup'>Sign Up</a>
    """


@app.route("/about")
def about():
    return "<h1>About Page</h1><a href='/'>Home</a>"


@app.route("/contact")
def contact():
    return "<h1>Contact Page</h1><a href='/'>Home</a>"


# ---------------- SIGN UP ----------------

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        users = load_users()

        # Check duplicate username
        for user in users:
            if user["username"] == username:
                return "<h3>Username already exists!</h3><a href='/signup'>Try Again</a>"

        # Add new user
        users.append({
            "username": username,
            "password": password
        })

        save_users(users)

        # Redirect to login
        return redirect(url_for("login"))

    return """
    <h1>Sign Up</h1>
    <form method="POST">
        Username: <input name="username" required><br>
        Password: <input name="password" type="password" required><br>
        <button type="submit">Sign Up</button>
    </form>
    <a href='/'>Home</a>
    """


# ---------------- LOGIN ----------------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        users = load_users()

        for user in users:
            if user["username"] == username and user["password"] == password:
                return f"<h3>Welcome, {username}!</h3><a href='/'>Home</a>"

        return "<h3>Invalid credentials</h3><a href='/login'>Try Again</a>"

    return """
    <h1>Login</h1>
    <form method="POST">
        Username: <input name="username" required><br>
        Password: <input name="password" type="password" required><br>
        <button type="submit">Login</button>
    </form>
    <a href='/'>Home</a>
    """


if __name__ == "__main__":
    app.run(debug=True)
