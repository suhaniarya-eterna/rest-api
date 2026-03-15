from flask import Flask, jsonify, render_template
import random

app = Flask(__name__)

# Predefined list of programming and developer quotes
quotes = [
    "Talk is cheap. Show me the code.",
    "Any fool can write code that a computer can understand. Good programmers write code that humans can understand.",
    "The best error message is the one that never shows up.",
    "Make it work, make it right, make it fast.",
    "Deleted code is debugged code.",
    "If debugging is the process of removing software bugs, then programming must be the process of putting them in.",
    "Simplicity is prerequisite for reliability.",
    "A language that does not affect the way you think about programming is not worth knowing.",
    "Programming is the art of telling another human what one wants the computer to do.",
    "Premature optimization is the root of all evil."
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api")
def api_info():
    return jsonify({"message": "Welcome to the Developer Quote API"})


@app.route("/quote")
def random_quote():
    return jsonify({"quote": random.choice(quotes)})


@app.route("/quotes")
def all_quotes():
    return jsonify({"quotes": quotes})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
