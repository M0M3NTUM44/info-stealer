# utils.py - Logging and helper functions
import sys
import socket
import getpass
import logging
from datetime import datetime

# Setup simple logging to console
def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='[%(asctime)s] %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger("Harvester")

def get_target_info():
    """Collect hostname, username, and IP address (first non-loopback)"""
    hostname = socket.gethostname()
    username = getpass.getuser()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
    except Exception:
        ip = "127.0.0.1"
    return {
        "hostname": hostname,
        "username": username,
        "ip_address": ip,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }