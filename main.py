from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    feedback_html = ""
    steps_html = ""

    if request.method == "POST":

        problem = request.form.get("problem", "")
        correct_answer = request.form.get("correct_answer", "")
        user_answer = request.form.get("user_answer", "")
        steps = request.form.get("steps", "").split("\n")

        # Build step review
        step_list = ""
        for i, step in enumerate(steps, start=1):
            if step.strip() != "":
                step_list += f"<p>Step {i}: {step}</p>"

        if step_list:
            steps_html = f"""
            <div class='box'>
                <h3>🧠 Step Review</h3>
                {step_list}
            </div>
            """

        # Answer check
        if user_answer.strip().lower() == correct_answer.strip().lower():
            result = "✅ Final answer is correct!"
        else:
            result = f"❌ Incorrect. Correct answer: {correct_answer}"

        feedback_html = f"""
        <div class='box'>
            <h3>📊 Feedback</h3>
            <p>{result}</p>
        </div>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>StudyMirror AI</title>

        <style>
            body {{
                font-family: Arial;
                background: linear-gradient(135deg,#0f172a,#020617);
                color: white;
                padding: 40px;
            }}

            .container {{
                max-width: 800px;
                margin: auto;
                background: #1e293b;
                padding: 30px;
                border-radius: 15px;
            }}

            h1 {{
                color: #38bdf8;
            }}

            input, textarea {{
                width: 100%;
                padding: 12px;
                margin: 10px 0;
                border-radius: 8px;
                border: none;
            }}

            button {{
                padding: 12px 25px;
                background: #38bdf8;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                cursor: pointer;
            }}

            .box {{
                background: #020617;
                padding: 20px;
                border-radius: 12px;
                margin-top: 20px;
            }}
        </style>
    </head>

    <body>

    <div class="container">

        <h1>📘 StudyMirror AI</h1>
        <p>Analyze how you think while solving problems.</p>

        <form method="POST">

            <label>Math Problem</label>
            <input name="problem" required>

            <label>Correct Final Answer</label>
            <input name="correct_answer" required>

            <label>Your Step-by-Step Solution</label>
            <textarea name="steps" rows="6"></textarea>

            <label>Your Final Answer</label>
            <input name="user_answer" required>

            <button type="submit">Analyze Thinking</button>

        </form>

        {steps_html}
        {feedback_html}

    </div>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
