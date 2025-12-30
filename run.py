"""NetMapper application entry point.

This script starts the Flask web server for the network monitoring dashboard.
For production deployment, use a WSGI server like Gunicorn.

Usage:
    python run.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from web.app import create_app

if __name__ == "__main__":
    app = create_app()
    print("\n" + "="*60)
    print("🛡️  NetMapper - Network Security Monitor")
    print("="*60)
    print("Server starting on http://localhost:5000")
    print("Press CTRL+C to stop")
    print("="*60 + "\n")
    app.run(debug=True, port=5000, host='0.0.0.0')
