
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>My Cloud App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eef2ff;
            text-align: center;
            padding: 80px 20px;
        }

        .container {
            background: white;
            max-width: 450px;
            margin: auto;
            padding: 35px;
            border-radius: 15px;
            box-shadow: 0 5px 20px #cbd5e1;
        }

        h1 { color: #1e3a8a; }

        input {
            width: 90%;
            padding: 12px;
            margin: 15px 0;
            border: 1px solid #ccc;
            border-radius: 6px;
        }

        button {
            background: #2563eb;
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 6px;
            cursor: pointer;
        }

        h2 { color: green; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome to My Cloud App</h1>

        <form method="POST">
            <input type="text" name="username"
                   placeholder="Enter your name" required>
            <br>
            <button type="submit">Submit</button>
        </form>

        {% if greeting %}
            <h2>{{ greeting }}</h2>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    greeting = ""

    if request.method == "POST":
        name = request.form.get("username", "").strip()

        if name:
            greeting = f"Hello, {name}!"

    return render_template_string(HTML, greeting=greeting)
