from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Student Event Registration</h1>
    <p>Welcome to my PaaS application!</p>
    <p>This application is built using Python Flask.</p>
    """

app.run(host="0.0.0.0", port=5000)
