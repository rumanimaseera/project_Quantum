"""
QuantumGuard AI – Vulnerable Demo Application
⚠️ This code is INTENTIONALLY INSECURE for testing & research purposes.
DO NOT use in production.
"""

import hashlib
import random
import base64
import time
import ssl
import socket
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5

# -----------------------------
# 1. WEAK PASSWORD HASHING
# -----------------------------

def hash_password_md5(password: str) -> str:
    """
    ❌ VulnerABLE
    - MD5 is broken (collision attacks)
    - Not quantum-safe
    """
    return hashlib.md5(password.encode()).hexdigest()

# -----------------------------
# 2. HARDCODED CREDENTIALS
# -----------------------------

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"   # ❌ Hardcoded secret

def admin_login(username, password):
    return username == ADMIN_USERNAME and password == ADMIN_PASSWORD

# -----------------------------
# 3. INSECURE TOKEN GENERATION
# -----------------------------

def generate_auth_token(username: str) -> str:
    """
    ❌ VulnerABLE
    - No encryption
    - No signature
    """
    payload = f"{username}:{int(time.time())}"
    return base64.b64encode(payload.encode()).decode()

# -----------------------------
# 4. WEAK RANDOM SESSION ID
# -----------------------------

def generate_session_id():
    """
    ❌ VulnerABLE
    - Predictable random()
    """
    return random.randint(100000, 999999)

# -----------------------------
# 5. LEGACY RSA (QUANTUM-VULNERABLE)
# -----------------------------

def generate_weak_rsa_key():
    """
    ❌ VulnerABLE
    - RSA 1024 broken by Shor's Algorithm
    """
    return RSA.generate(1024)

def rsa_encrypt(public_key, data: str) -> str:
    cipher = PKCS1_v1_5.new(public_key)
    encrypted = cipher.encrypt(data.encode())
    return base64.b64encode(encrypted).decode()

# -----------------------------
# 6. INSECURE TLS CONNECTION
# -----------------------------

def insecure_tls_connect(host="example.com", port=443):
    """
    ❌ VulnerABLE
    - SSL certificate verification disabled
    """
    context = ssl._create_unverified_context()
    sock = socket.create_connection((host, port))
    return context.wrap_socket(sock, server_hostname=host)

# -----------------------------
# MAIN DEMO
# -----------------------------

def main():
    print("=== QuantumGuard Vulnerable Demo ===")

    # Password storage
    pwd_hash = hash_password_md5("password123")
    print("[!] Stored MD5 password hash:", pwd_hash)

    # Admin login
    if admin_login("admin", "admin123"):
        print("[!] Admin logged in using hardcoded password")

    # Token generation
    token = generate_auth_token("maseera")
    print("[!] Insecure auth token:", token)

    # Session ID
    session_id = generate_session_id()
    print("[!] Weak session ID:", session_id)

    # RSA encryption
    rsa_key = generate_weak_rsa_key()
    encrypted = rsa_encrypt(rsa_key.publickey(), "Sensitive Data")
    print("[!] Encrypted using RSA-1024:", encrypted)

    print("=== End of vulnerable flow ===")

if __name__ == "__main__":
    main()
