"""Web application routes and view handlers."""

from flask import render_template
from db.database import Device, Alert

def register_routes(app):
    """Register all Flask routes.
    
    Args:
        app: Flask application instance
    """
    
    @app.route('/')
    def index():
        """Render the main dashboard with devices and alerts."""
        devices = Device.query.all()
        alerts = Alert.query.order_by(Alert.timestamp.desc()).limit(5).all()
        return render_template('dashboard.html', devices=devices, alerts=alerts)