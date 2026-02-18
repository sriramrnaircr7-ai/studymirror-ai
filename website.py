from flask import Flask, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "studymirror_secret"

users = {}
progress_data = {}


# ---------------- INTRO PAGE ----------------
@app.route("/")
def intro():
    return """
    <html>
    <head>
    <title>StudyMirror AI</title>
    <style>
    body{
        font-family:Poppins;
        background:linear-gradient(135deg,#020617,#0f172a);
        color:white;
        text-align:center;
        padding-top:120px;
    }
    a{
        padding:15px 30px;
        background:#38bdf8;
        color:white;
        text-decoration:none;
        border-radius:10px;
        margin:10px;
    }
    </style>
    </head>

    <body>
        <h1>📘 StudyMirror AI</h1>
        <p>AI that understands how you think.</p>

        <a href='/login'>Login</a>
        <a href='/register'>Register</a>
    </body>
    </html>
    """


# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        users[username] = password
        progress_data[username] = 0

        return redirect("/login")

    return """
    <h2>Register</h2>
    <form method='POST'>
        <input name='username' placeholder='Username'><br>
        <input name='password' placeholder='Password'><br>
        <button>Register</button>
    </form>
    """


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if users.get(username) == password:
            session["user"] = username
            return redirect("/dashboard")

    return """
    <h2>Login</h2>
    <form method='POST'>
        <input name='username'><br>
        <input name='password'><br>
        <button>Login</button>
    </form>
    """


# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    user = session["user"]
    progress = progress_data.get(user,0)

    return f"""
    <h1>Welcome {user}</h1>

    <p>Progress: {progress}%</p>

    <a href='/analyzer'>Study Analyzer</a><br>
    <a href='/quiz'>Take Quiz</a><br>
    <a href='/logout'>Logout</a>
    """


# ---------------- ANALYZER ----------------
@app.route("/analyzer", methods=["GET","POST"])
def analyzer():

    result = ""

    if request.method == "POST":
        correct = request.form["correct"]
        answer = request.form["answer"]

        if correct == answer:
            result = "Correct ✅"
        else:
            result = "Incorrect ❌"

    return f"""
    <h2>StudyMirror Analyzer</h2>

    <form method='POST'>
        Correct Answer: <input name='correct'><br>
        Your Answer: <input name='answer'><br>
        <button>Analyze</button>
    </form>

    <p>{result}</p>
    """


# ---------------- QUIZ ----------------
@app.route("/quiz", methods=["GET","POST"])
def quiz():

    score = ""

    if request.method == "POST":
        ans = request.form["q1"]

        if ans == "4":
            score = "Correct 🎉"
        else:
            score = "Wrong ❌"

    return f"""
    <h2>Math Quiz</h2>

    <form method='POST'>
        2 + 2 = ?
        <input name='q1'>
        <button>Submit</button>
    </form>

    <p>{score}</p>
    """


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user",None)
    return redirect("/")


app.run(debug=True)
