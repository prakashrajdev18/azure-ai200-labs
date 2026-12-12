from flask import Flask
app = Flask(__name__)

@app.get("/")
def home():
    return "Hello from AI-200 lab 1 - v1"
