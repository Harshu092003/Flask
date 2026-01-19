from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# In-memory "database"
users = {}

@app.route("/")
def home():
    return "Flask Auth API Running 🚀"


@app.route("/about")
def about():
    return "This is Flask"

@app.route("/greet", methods=["GET", "POST"])
def greet():
    if request.method == "POST":
        name = request.form.get("name", "Guest")
        return f"Hello {name} "

    return """
        <form method="post">
            <input name="name" placeholder="Enter name">
            <button type="submit">Submit</button>
        </form>
    """


@app.route("/api/signup", methods=["GET", "POST"])
def signup():
    if request.method == "GET":
        return """
        <h2>Signup</h2>
        <form method="post">
            <input name="username" placeholder="Username" required><br><br>
            <input name="password" type="password" placeholder="Password" required><br><br>
            <button type="submit">Signup</button>
        </form>
        """

    # POST logic
    username = request.form.get("username")
    password = request.form.get("password")

    if not username or not password:
        return "Username and password required", 400

    if username in users:
        return "User already exists", 400

    hashed_password = generate_password_hash(password)
    users[username] = hashed_password

    return "User created successfully "

@app.route("/api/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return """
        <h2>Login</h2>
        <form method="post">
            <input name="username" placeholder="Username" required><br><br>
            <input name="password" type="password" placeholder="Password" required><br><br>
            <button type="submit">Login</button>
        </form>
        """

    username = request.form.get("username")
    password = request.form.get("password")

    if username not in users:
        return "Invalid credentials", 401

    if not check_password_hash(users[username], password):
        return "Invalid credentials", 401

    return "Login successful ✅"

if __name__ == "__main__":
    app.run(debug=True)


