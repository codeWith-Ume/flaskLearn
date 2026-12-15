from flask import Flask

app = Flask(__name__)

@app.route('/')
def hellow_world():
    return "Hellowww"


@app.route("/user/<username>/post/<post_id>")
def post(username,post_id):
    return f"User: {username}, Post: {post_id}"

if __name__ == "__main__":
    app.run()