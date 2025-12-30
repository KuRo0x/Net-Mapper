# NetMapper API Documentation

## Core Modules

### `core.discovery`

Network device discovery using ARP protocol.

#### Functions

##### `get_local_ip() -> str`

Detects the local machine's IP address.

**Returns:**
- `str`: Local IP address (e.g., "192.168.1.100")

**Example:**
```python
from core.discovery import get_local_ip

my_ip = get_local_ip()
print(f"My IP: {my_ip}")
```

##### `scan_network(ip_range: str) -> list`

Performs ARP-based network scan.

**Parameters:**
- `ip_range` (str): Network range in CIDR notation (e.g., "192.168.1.0/24")

**Returns:**
- `list`: List of dictionaries with 'ip' and 'mac' keys

**Example:**
```python
from core.discovery import scan_network

devices = scan_network("192.168.1.0/24")
for device in devices:
    print(f"{device['ip']} - {device['mac']}")
```

---

### `core.passive_sniffer`

Passive network traffic monitoring.

#### Functions

##### `start_sniffing(app)`

Starts passive packet capture and device detection.

**Parameters:**
- `app`: Flask application context

**Example:**
```python
from core.passive_sniffer import start_sniffing
from web.app import create_app

app = create_app()
start_sniffing(app)  # Runs continuously
```

---

### `core.correlation_engine`

Device tracking and database synchronization.

#### Functions

##### `update_devices_in_db(found_devices: list, app)`

Updates database with discovered devices and generates alerts.

**Parameters:**
- `found_devices` (list): List of device dictionaries
- `app`: Flask application context

**Example:**
```python
from core.correlation_engine import update_devices_in_db
from web.app import create_app

app = create_app()
devices = [{'ip': '192.168.1.100', 'mac': '00:11:22:33:44:55'}]
update_devices_in_db(devices, app)
```

---

## Database Models

### `Device`

Represents a network device.

**Attributes:**
- `id` (int): Primary key
- `mac_address` (str): Unique MAC address
- `ip_address` (str): Current IP address
- `hostname` (str): Device hostname
- `vendor` (str): Device manufacturer
- `trust_level` (str): 'known', 'new', or 'suspicious'
- `is_active` (bool): Current connection status
- `first_seen` (datetime): Initial detection timestamp
- `last_seen` (datetime): Most recent activity

**Example:**
```python
from db.database import Device
from web.app import create_app

app = create_app()
with app.app_context():
    devices = Device.query.all()
    for device in devices:
        print(f"{device.ip_address} - {device.mac_address}")
```

### `Alert`

Security alerts and notifications.

**Attributes:**
- `id` (int): Primary key
- `device_id` (int): Foreign key to Device
- `alert_type` (str): Alert category
- `message` (str): Alert description
- `timestamp` (datetime): When alert was generated
- `resolved` (bool): Resolution status

**Example:**
```python
from db.database import Alert
from web.app import create_app

app = create_app()
with app.app_context():
    alerts = Alert.query.filter_by(resolved=False).all()
    for alert in alerts:
        print(f"{alert.alert_type}: {alert.message}")
```

---

## Web Routes

### `GET /`

Main dashboard view.

**Returns:**
- HTML page with devices and alerts

**Template Variables:**
- `devices`: List of Device objects
- `alerts`: List of recent Alert objects (max 5)

---

## Configuration

Edit `config.py` to customize:

```python
# Server settings
HOST = '0.0.0.0'
PORT = 5000
DEBUG = True

# Scan settings
SCAN_TIMEOUT = 2  # seconds

# Alert settings
MAX_ALERTS_DISPLAY = 5
```

---

## Usage Examples

### Complete Scan and Display

```python
from core.discovery import get_local_ip, scan_network
from core.correlation_engine import update_devices_in_db
from web.app import create_app

# Setup
app = create_app()
my_ip = get_local_ip()
network = ".".join(my_ip.split('.')[:-1]) + ".0/24"

# Scan
devices = scan_network(network)

# Save to database
update_devices_in_db(devices, app)

# Query results
with app.app_context():
    from db.database import Device
    all_devices = Device.query.all()
    print(f"Total devices: {len(all_devices)}")
```

### Custom Alert Generation

```python
from db.database import db, Alert, Device
from web.app import create_app

app = create_app()
with app.app_context():
    # Find a specific device
    device = Device.query.filter_by(mac_address="00:11:22:33:44:55").first()
    
    if device:
        # Create custom alert
        alert = Alert(
            device_id=device.id,
            alert_type="CUSTOM",
            message=f"Custom alert for {device.ip_address}"
        )
        db.session.add(alert)
        db.session.commit()
```
