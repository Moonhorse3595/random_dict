from flask import Flask
from secrets import randbelow

app = Flask(__name__)
with open("dict.txt", "r") as f:
    words = f.read().splitlines()
@app.route('/')
def home():
    return f"<h2>{words[randbelow(len(words))]}</h2><h1>再抽一次請刷新，可以提議跟多句話!</h1>"