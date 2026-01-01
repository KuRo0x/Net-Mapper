# NetMapper - Project Overview

## 📋 Complete File Listing

### Root Files
```
.gitignore              # Git ignore patterns
__init__.py             # Package initialization
config.py               # Configuration settings
LICENSE                 # MIT License
MANIFEST.in             # Package manifest
README.md               # Main documentation
requirements.txt        # Python dependencies
run.py                  # Application entry point
setup.py                # Package installer
```

### Core Package (`core/`)
Network discovery and monitoring functionality
```
__init__.py
correlation_engine.py  # Device tracking & database sync
discovery.py           # ARP-based network scanning
passive_sniffer.py     # Passive packet capture
```

### Database Package (`db/`)
Data models and persistence
```
__init__.py
database.py            # SQLAlchemy models (Device, Alert, ActivityLog)
```

### Web Package (`web/`)
Flask web application and interface
```
__init__.py
app.py                 # Flask application factory
routes.py              # Web routes and views
templates/
  └─ dashboard.html    # Main dashboard template
static/
  ├─ css/
  │  └─ style.css      # Custom styles (optional)
  ├─ js/
  │  └─ main.js        # Custom JavaScript (optional)
  └─ img/              # Images directory
```

### Scripts (`scripts/`)
Utility and helper scripts
```
quick_scan.py          # Quick network scan utility
start_monitor.py       # Passive monitoring starter
```

### Documentation (`docs/`)
Project documentation
```
API.md                 # API documentation and examples
INSTALLATION.md        # Installation instructions
```

### Data (`data/`)
Runtime data storage (auto-generated)
```
netmapper.db           # SQLite database (created on first run)
```

---

## 🎯 Quick Command Reference

### Development
```bash
# Start web dashboard
python run.py

# Run quick scan (requires admin)
python scripts/quick_scan.py

# Start passive monitor (requires admin)
python scripts/start_monitor.py
```

### Installation
```bash
# Install as package
pip install -e .

# Or use directly
pip install -r requirements.txt
```

### Testing
```bash
# Test imports
python -c "from web.app import create_app; print('✅ Success')"

# Test scan function
python core/discovery.py

# Test database
python -c "from web.app import create_app; app = create_app(); print('✅ DB OK')"
```

---

## 📊 Module Dependencies

```
run.py
 └─ web.app
     ├─ db.database (SQLAlchemy models)
     └─ web.routes
         └─ db.database (queries)

core.discovery
 └─ scapy (ARP scanning)

core.passive_sniffer
 ├─ scapy (packet capture)
 └─ core.correlation_engine

core.correlation_engine
 ├─ db.database
 └─ core.discovery
```

---

## 🔧 Configuration Options

Edit `config.py`:
- Database path
- Server host/port
- Scan timeout
- Alert settings
- Logging level

---

## 📝 Next Steps

1. **Customize**: Edit `config.py` for your environment
2. **Brand**: Add logo to `web/static/img/`
3. **Extend**: Add new routes in `web/routes.py`
4. **Document**: Update `docs/` for your use case
5. **Deploy**: Use Gunicorn/Nginx for production

---

## 🤝 File Organization Philosophy

- **Separation of Concerns**: Core, DB, and Web are independent
- **Modularity**: Each module can be tested independently
- **Documentation**: Comprehensive docs for users and developers
- **Scripts**: Utility scripts separate from core code
- **Configuration**: Centralized in `config.py`
- **Standards**: Follows Python packaging best practices

---

## 📦 Package Distribution

Ready to share? The project includes:
- `setup.py` for pip installation
- `MANIFEST.in` for package data
- `LICENSE` for open source
- Complete documentation

Install as a package:
```bash
pip install git+https://github.com/yourusername/net-mapper.git
```

Or build and distribute:
```bash
python setup.py sdist bdist_wheel
pip install dist/netmapper-1.0.0-py3-none-any.whl
```

---

**Total Files:** 25 files across 6 directories
**Lines of Code:** ~1000+ lines of Python
**Documentation:** 3 markdown files
**Ready for:** Development, testing, and deployment
