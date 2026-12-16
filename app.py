from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# configure the database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///event_database.db'  #Tells Flask where the database is located.
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False #Disables unnecessary modification tracking.

#Initialize the db
db = SQLAlchemy(app) #Connects SQLAlchemy with our Flask application.

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event = db.Column(db.String(200), nullable=False)
# @app.route('/')
# def hellow_world():
#     return "Hellowww"


# @app.route("/user/<username>/post/<post_id>")
# def post(username,post_id):
#     return f"User: {username}, Post: {post_id}"

@app.route('/')
def home():
    return "Welcome to my Event log!"

#Create the database
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run()

