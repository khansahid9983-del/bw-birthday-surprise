import os
from flask import Flask, render_template, send_from_directory

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))

app = Flask(
    __name__,
    template_folder=os.path.join(PROJECT_ROOT, "templates"),
    static_folder=os.path.join(PROJECT_ROOT, "assets"),
    static_url_path="/assets",
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/assets/<path:filename>")
def custom_assets(filename):
    return send_from_directory(os.path.join(PROJECT_ROOT, "assets"), filename)


@app.route("/promises")
def promises():
    return render_template("promises.html")


@app.route("/cake-surprise")
def cake_surprise():
    return render_template("cake_surprise.html")


@app.route("/flowers")
def flowers():
    return render_template("flowers.html")


@app.route("/promise/1")
def promise_one():
    return render_template("promise1.html")


@app.route("/promise/2")
def promise_two():
    return render_template("promise2.html")


@app.route("/promise/3")
def promise_three():
    return render_template("promise3.html")


@app.route("/birthday-note")
def birthday_note():
    return render_template("birthday_note.html")


if __name__ == "__main__":
    app.run(debug=True)