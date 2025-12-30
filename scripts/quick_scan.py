"""Quick start script for NetMapper.

This script provides a simple way to run network scans and start monitoring.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.discovery import scan_network, get_local_ip
from core.correlation_engine import update_devices_in_db
from web.app import create_app
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def quick_scan():
    """Perform a quick network scan and update the database."""
    logger.info("=" * 60)
    logger.info("NetMapper - Quick Network Scan")
    logger.info("=" * 60)
    
    app = create_app()
    
    # Get network range
    my_ip = get_local_ip()
    network_range = ".".join(my_ip.split('.')[:-1]) + ".0/24"
    
    logger.info(f"Your IP: {my_ip}")
    logger.info(f"Scanning: {network_range}")
    logger.info("")
    
    # Scan network
    devices = scan_network(network_range)
    
    if devices:
        logger.info(f"Found {len(devices)} devices")
        update_devices_in_db(devices, app)
        logger.info("✅ Results saved to database")
        logger.info("📊 View at: http://localhost:5000")
    else:
        logger.warning("No devices found. Run as Administrator for better results.")
    
    logger.info("=" * 60)


if __name__ == "__main__":
    try:
        quick_scan()
    except PermissionError:
        logger.error("❌ Permission denied. Run as Administrator (Windows) or with sudo (Linux/Mac)")
    except Exception as e:
        logger.error(f"❌ Error: {e}")
        sys.exit(1)
