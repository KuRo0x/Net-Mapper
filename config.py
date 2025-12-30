"""Configuration settings for NetMapper application."""

import os

# Base directory of the application
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Database configuration
DATABASE_PATH = os.path.join(BASE_DIR, 'data', 'netmapper.db')
SQLALCHEMY_DATABASE_URI = f'sqlite:///{DATABASE_PATH}'
SQLALCHEMY_TRACK_MODIFICATIONS = False

# Flask configuration
DEBUG = True
HOST = '0.0.0.0'
PORT = 5000

# Network scanning configuration
SCAN_TIMEOUT = 2  # seconds
DEFAULT_NETWORK_RANGE = None  # Auto-detect if None

# Alert configuration
MAX_ALERTS_DISPLAY = 5  # Number of alerts to show on dashboard

# Security settings
TRUST_LEVELS = ['known', 'new', 'suspicious']
DEFAULT_TRUST_LEVEL = 'new'

# Logging configuration
LOG_LEVEL = 'INFO'  # DEBUG, INFO, WARNING, ERROR, CRITICAL
