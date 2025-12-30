"""Passive network traffic monitoring module."""

from scapy.all import sniff, ARP, IP, Ether
from core.correlation_engine import update_devices_in_db
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def process_packet(packet, app):
    """Process captured network packets and extract device information.
    
    Args:
        packet: Scapy packet object
        app: Flask application context
    """
    device_info = None

    if packet.haslayer(ARP):
        device_info = {'ip': packet.psrc, 'mac': packet.hwsrc}
    elif packet.haslayer(IP):
        mac = packet[Ether].src if Ether in packet else None
        if mac:
            device_info = {'ip': packet[IP].src, 'mac': mac}

    if device_info:
        update_devices_in_db([device_info], app)

def start_sniffing(app):
    """Start passive network traffic monitoring.
    
    Args:
        app: Flask application context for database access
    """
    logger.info("Passive sniffer started - monitoring network traffic")
    
    sniff(prn=lambda pkt: process_packet(pkt, app), store=0)

if __name__ == "__main__":
    from web.app import create_app
    app = create_app()
    start_sniffing(app)