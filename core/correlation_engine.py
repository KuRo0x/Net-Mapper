"""Correlation engine for device tracking and database synchronization."""

from db.database import db, Device, Alert
from core.discovery import scan_network, get_local_ip
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def update_devices_in_db(found_devices, app):
    """Update database with discovered devices and generate alerts.
    
    Args:
        found_devices (list): List of device dictionaries with 'ip' and 'mac'
        app: Flask application context for database access
    """
    with app.app_context():
        for d in found_devices:
            existing_device = Device.query.filter_by(mac_address=d['mac']).first()

            if existing_device:
                existing_device.ip_address = d['ip']
                existing_device.is_active = True
                logger.debug(f"Updated device: {d['mac']}")
            else:
                new_dev = Device(
                    mac_address=d['mac'],
                    ip_address=d['ip'],
                    trust_level='new'
                )
                db.session.add(new_dev)
                
                new_alert = Alert(
                    alert_type='NEW_DEVICE',
                    message=f"New device detected! MAC: {d['mac']} | IP: {d['ip']}"
                )
                db.session.add(new_alert)
                logger.warning(f"New device detected: {d['mac']} at {d['ip']}")

        db.session.commit()

if __name__ == "__main__":
    from web.app import create_app
    app = create_app()

    my_ip = get_local_ip()
    network = ".".join(my_ip.split('.')[:-1]) + ".0/24"
    
    logger.info(f"Starting network scan: {network}")
    results = scan_network(network)
    
    update_devices_in_db(results, app)
    logger.info(f"Scan complete. Found {len(results)} devices.")