from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField,EmailField
from wtforms.validators import DataRequired,Email ,Length, EqualTo


app = Flask(__name__)

#secret_key for wtforms
app.config['SECRET_KEY'] = 'idontknowwanythingg'

#secet key for flash  messages
# app.secret_key = "heythisismysecretkey"

# configure the database
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///event_database.db'  #Tells Flask where the database is located.
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False #Disables unnecessary modification tracking.

#Initialize the db
# db = SQLAlchemy(app) #Connects SQLAlchemy with our Flask application.

# class Event(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     event = db.Column(db.String(200), nullable=False)


# #Insert data to database
# def add_event(event_description):
#     new_event = Event(event=event_description)

#     db.session.add(new_event)

#     db.session.commit()
# @app.route('/')
# def hellow_world():
#     return "Hellowww"


# @app.route("/user/<username>/post/<post_id>")
# def post(username,post_id):
#     return f"User: {username}, Post: {post_id}"

# @app.route('/')
# def home():
#     return render_template('home.html', eventsList=events)

# #Create the database
# with app.app_context():
#     db.create_all()
#     add_event("Today I learned Flask-SQLAlchemy!")

#     events = db.session.execute(db.select(Event)).scalars().all()
#     print(events)

# if __name__ == "__main__":
#     app.run(debug=True)


# @app.route('/success')
# def success():
#     return render_template('success.html')

# @app.route('/')
# def home():
#     return render_template('home.html')

# @app.route('/about')
# def about():
#     return render_template('about.html')

# @app.route('/contact')
# def about():
#     return render_template('contact.html')

# @app.route('/submit', methods = ['POST'])
# def submit():
#     username = request.form['username']
#     passowrd = request.form['password']
#     #save
#     flash("login succesful")
#     return redirect(url_for('success'))

# if __name__ == '__main__':
#     app.run()




# class LoginForm(FlaskForm):
#     username = StringField('Username', validators=[DataRequired(), length(min=3, max=20)])
#     password = PasswordField('Password', validators=[DataRequired(), length(min=6)])
#     submit = SubmitField("Login")

# @app.route('/login')
# def login():
#     form = LoginForm()
#     if form.validate_on_submit():
#         username = form.username.data
#         password = password.username.data
#         return f"Wecome {username}"
#     return render_template('login.html', form= form)

# if __name__ == '__main__':
#     app.run()

class Register(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=6, max=20)])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

@app.route('/register', methods=['GET','POST'])
def register():
    form = Register()
    if form.validate_on_submit():
        username = form.username.data
        email = form.email.data
        password = form.password.data
        return f"Welcome {username}"
    return render_template('register.html', form=form)

if __name__ == '__main__':
    app.run(debug=True)