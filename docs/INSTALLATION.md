# NetMapper Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Administrator/root privileges (for network scanning)

## Installation Steps

### 1. Clone or Download

```bash
cd /path/to/Net-Mapper
```

### 2. Create Virtual Environment

**Windows:**
```powershell
python -m venv .venv
.venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python -c "from web.app import create_app; print('✅ Installation successful!')"
```

## First Run

### Start the Web Dashboard

```bash
python run.py
```

Open your browser to: **http://localhost:5000**

### Run Your First Scan (Windows)

1. Right-click PowerShell
2. Select "Run as Administrator"
3. Navigate to the project:
   ```powershell
   cd C:\path\to\Net-Mapper
   .venv\Scripts\activate
   python scripts\quick_scan.py
   ```

### Run Your First Scan (Linux/Mac)

```bash
sudo python scripts/quick_scan.py
```

## Troubleshooting

### Module Not Found Errors

Make sure you've activated the virtual environment:
```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### Permission Errors

Network scanning requires elevated privileges:
- **Windows**: Run PowerShell as Administrator
- **Linux/Mac**: Use `sudo` before commands

### Firewall Blocking

If no devices are found, check your firewall settings and ensure the application is allowed to send ARP packets.

## Next Steps

After installation, see the main [README.md](../README.md) for usage instructions.
