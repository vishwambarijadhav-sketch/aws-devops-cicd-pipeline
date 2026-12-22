
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>My First DevOps Project</h1>
    <h2>Successfully deployed!</h2>
    <p>Automated using AWS, Docker and GitHub Actions.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
