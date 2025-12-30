"""Start passive network monitoring.

This script starts the passive sniffer for continuous monitoring.
Requires administrator/root privileges.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.passive_sniffer import start_sniffing
from web.app import create_app
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def start_monitor():
    """Start passive network monitoring."""
    logger.info("=" * 60)
    logger.info("NetMapper - Passive Network Monitor")
    logger.info("=" * 60)
    logger.info("Starting continuous monitoring...")
    logger.info("Press Ctrl+C to stop")
    logger.info("=" * 60)
    logger.info("")
    
    app = create_app()
    
    try:
        start_sniffing(app)
    except KeyboardInterrupt:
        logger.info("\n✅ Monitoring stopped by user")
    except PermissionError:
        logger.error("❌ Permission denied. Run as Administrator (Windows) or with sudo (Linux/Mac)")
    except Exception as e:
        logger.error(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    start_monitor()
