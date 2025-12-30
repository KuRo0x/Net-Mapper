"""Network discovery module using ARP scanning."""

from scapy.all import ARP, Ether, srp
import socket
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_local_ip():
    """Detect the local machine's IP address.
    
    Returns:
        str: Local IP address or '127.0.0.1' if detection fails
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

def scan_network(ip_range):
    """Perform ARP-based network device discovery.
    
    Args:
        ip_range (str): Network range in CIDR notation (e.g., '192.168.1.0/24')
    
    Returns:
        list: List of dictionaries containing 'ip' and 'mac' for each discovered device
    """
    logger.info(f"Scanning network: {ip_range}")
    
    arp = ARP(pdst=ip_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether/arp

    result = srp(packet, timeout=2, verbose=False)[0]

    devices = []
    for sent, received in result:
        devices.append({'ip': received.psrc, 'mac': received.hwsrc})

    return devices

if __name__ == "__main__":
    my_ip = get_local_ip()
    network_to_scan = ".".join(my_ip.split('.')[:-1]) + ".0/24"
    
    logger.info(f"Local IP: {my_ip}")
    logger.info(f"Scanning: {network_to_scan}")
    
    found_devices = scan_network(network_to_scan)
    
    logger.info(f"\nDiscovered {len(found_devices)} devices:")
    for d in found_devices:
        logger.info(f"  {d['ip']:<15} {d['mac']}")