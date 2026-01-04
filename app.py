from flask import Flask
from flask_migrate import Migrate
from flask_restful import Api
from flask_mail import Mail
from models import db

app = Flask(__name__)
# Database configuration - using SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Allow less strict JSON response formatting
app.json.compact = False

# Flask-Mail configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your-email@gmail.com'
app.config['MAIL_PASSWORD'] = 'your-password'

# Initialize extensions
mail = Mail(app)
migrate = Migrate(app, db)
db.init_app(app)
api = Api(app)

@app.route('/')
def index():
    return '<h1>Superheroes API</h1>'

# Import routes from the routes module
# This registers the routes with the Flask app
from routes.heros import *

if __name__ == '__main__':
    app.run(port=5555, debug=True)
