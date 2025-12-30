"""Database models and configuration for NetMapper.

This module defines the SQLAlchemy models for:
- Device: Network devices discovered on the network
- Alert: Security alerts and notifications
- ActivityLog: Device activity tracking
"""

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

# Initialize the db object (we will link this to the Flask app later)
db = SQLAlchemy()

class Device(db.Model):
    """Network device model.
    
    Attributes:
        id: Primary key
        mac_address: Unique MAC address identifier
        ip_address: Current IP address (may change)
        hostname: Device hostname if available
        vendor: Device manufacturer from MAC OUI
        trust_level: Security classification (known/new/suspicious)
        is_gateway: Whether device is the network gateway
        is_active: Current connection status
        first_seen: Timestamp of initial detection
        last_seen: Timestamp of most recent activity
    """
    __tablename__ = 'devices'

    id = db.Column(db.Integer, primary_key=True)
    mac_address = db.Column(db.String(17), unique=True, nullable=False)
    ip_address = db.Column(db.String(15), nullable=True)
    hostname = db.Column(db.String(255), nullable=True)
    vendor = db.Column(db.String(255), nullable=True)
    
    # Trust levels: 'known', 'new', 'suspicious'
    trust_level = db.Column(db.String(20), default='new')
    
    is_gateway = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)
    
    first_seen = db.Column(db.DateTime, default=datetime.utcnow)
    last_seen = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Device {self.ip_address} ({self.mac_address})>"

class Alert(db.Model):
    """Security alert model.
    
    Attributes:
        id: Primary key
        device_id: Foreign key to associated device
        alert_type: Alert category (NEW_DEVICE, MAC_SPOOF, etc.)
        message: Human-readable alert description
        timestamp: When the alert was generated
        resolved: Whether alert has been acknowledged
        device: Relationship to Device model
    """
    __tablename__ = 'alerts'

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id'))
    alert_type = db.Column(db.String(50)) # e.g., 'NEW_DEVICE', 'MAC_SPOOF'
    message = db.Column(db.String(255))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    resolved = db.Column(db.Boolean, default=False)
    
    # Relationship to access the device
    device = db.relationship('Device', backref='alerts')

class ActivityLog(db.Model):
    """Device activity tracking model.
    
    Attributes:
        id: Primary key
        mac_address: Device MAC address
        protocol: Network protocol (ARP, DNS, TCP, etc.)
        timestamp: When activity occurred
    """
    __tablename__ = 'activity_log'

    id = db.Column(db.Integer, primary_key=True)
    mac_address = db.Column(db.String(17), nullable=False)
    protocol = db.Column(db.String(10)) # ARP, DNS, TCP, etc.
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)