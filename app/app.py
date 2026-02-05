from flask import Flask
app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>Test reussi !</h1><p>Ceci est mon application deployee via CI/CD.</p>"