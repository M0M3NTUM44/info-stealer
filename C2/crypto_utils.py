# crypto_utils.py - Simple AES encryption/decryption
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64
import json

def encrypt_json(data, key):
    """
    Encrypt a JSON-serializable object using AES-256-CBC.
    Returns base64 string of IV + ciphertext.
    """
    iv = os.urandom(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = json.dumps(data).encode('utf-8')
    padded = pad(plaintext, AES.block_size)
    ciphertext = cipher.encrypt(padded)
    encrypted = iv + ciphertext
    return base64.b64encode(encrypted).decode('ascii')

def decrypt_json(encrypted_b64, key):
    """Decrypt data encrypted by encrypt_json"""
    import os
    raw = base64.b64decode(encrypted_b64)
    iv = raw[:16]
    ciphertext = raw[16:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_padded = cipher.decrypt(ciphertext)
    plaintext = unpad(decrypted_padded, AES.block_size)
    return json.loads(plaintext.decode('utf-8'))