from flask import Flask
from secrets import randbelow

app = Flask(__name__)
with open("dict.txt", "r") as f:
    words = f.read().splitlines()
@app.route('/')
def home():
    return words[randbelow(len(words))]