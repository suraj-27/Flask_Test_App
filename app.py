from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome To Home Page"

@app.route("/about")
def about():
    return "Welcome To About Page"

if __name__ == "__main__":
    app.run(debug=True)