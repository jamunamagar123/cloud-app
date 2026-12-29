
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>My Cloud App</title>
    </head>
    <body>
        <h1>My Cloud App -  wrong Version </h1>
        <h2>Name: Jamuna budha</h2>
        <p>Welcome to my Cloud App!</p>
        <a href="/about">About</a>
    </body>
    </html>
    """

@app.route("/about")
def about():
    return """
    <html>
    <head>
        <title>About</title>
    </head>
    <body>
        <h1>About</h1>
        <p>This app runs on Render, a PaaS cloud.</p>
        <a href="/">Home</a>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
