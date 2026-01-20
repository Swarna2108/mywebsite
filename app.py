
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello, this is my website!</h1><p>It works on the internet.</p>"
