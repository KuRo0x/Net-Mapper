"""Flask application factory and configuration."""

from flask import Flask
from db.database import db
from web.routes import register_routes
import os

def create_app():
    """Create and configure the Flask application.
    
    Returns:
        Flask: Configured Flask application instance
    """
    basedir = os.path.abspath(os.path.dirname(__file__))
    app = Flask(__name__, 
                template_folder=os.path.join(basedir, 'templates'),
                static_folder=os.path.join(basedir, 'static'))
    
    basedir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(basedir, '..', 'data', 'netmapper.db')
    
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path.replace(os.sep, "/")}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Ensure data directory exists
    data_dir = os.path.dirname(db_path)
    os.makedirs(data_dir, exist_ok=True)

    db.init_app(app)
    register_routes(app)

    with app.app_context():
        db.create_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)
