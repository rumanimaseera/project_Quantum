import hashlib
import random
import time
import base64
import ssl
import socket
import requests
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5

# =========================================================
# HARDCODED SECRETS (CRITICAL VULNERABILITY)
# =========================================================
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"   # ❌ hardcoded credential
API_SECRET_KEY = "SECRET_API_KEY_12345"  # ❌ hardcoded secret


# =========================================================
# USER DATABASE (PLAINTEXT + WEAK HASHING)
# =========================================================
users_db = {}


def hash_password_md5(password: str) -> str:
    """
    INSECURE:
    - MD5 is broken (collision attacks)
    - Quantum-vulnerable
    """
    return hashlib.md5(password.encode()).hexdigest()


def hash_password_sha1(password: str) -> str:
    """
    INSECURE:
    - SHA-1 is broken
    """
    return hashlib.sha1(password.encode()).hexdigest()


def register_user(username: str, password: str):
    password_hash = hash_password_md5(password)
    users_db[username] = password_hash
    print(f"[+] User '{username}' registered using MD5 hash")


def login_user(username: str, password: str) -> bool:
    if username not in users_db:
        return False
    return users_db[username] == hash_password_md5(password)


# =========================================================
# WEAK SESSION MANAGEMENT
# =========================================================
def generate_session_id() -> str:
    """
    INSECURE:
    - Predictable random numbers
    """
    return str(random.randint(100000, 999999))


# =========================================================
# INSECURE AUTH TOKEN (NO SIGNATURE / NO ENCRYPTION)
# =========================================================
def generate_auth_token(username: str) -> str:
    """
    INSECURE:
    - Base64 is NOT encryption
    - No signature
    - Easily forgeable
    """
    payload = f"{username}:{int(time.time())}"
    return base64.b64encode(payload.encode()).decode()


def decode_auth_token(token: str) -> str:
    return base64.b64decode(token).decode()


# =========================================================
# LEGACY RSA CRYPTOGRAPHY (QUANTUM-VULNERABLE)
# =========================================================
def generate_rsa_1024_key():
    """
    INSECURE:
    - RSA 1024-bit
    - Broken by Shor’s Algorithm (quantum)
    """
    return RSA.generate(1024)


def rsa_encrypt(public_key, message: str) -> str:
    cipher = PKCS1_v1_5.new(public_key)
    encrypted = cipher.encrypt(message.encode())
    return base64.b64encode(encrypted).decode()


def rsa_decrypt(private_key, encrypted_message: str) -> str:
    cipher = PKCS1_v1_5.new(private_key)
    decoded = base64.b64decode(encrypted_message)
    return cipher.decrypt(decoded, None).decode()


# =========================================================
# INSECURE TLS / SSL CONFIGURATION
# =========================================================
def insecure_tls_connection(host: str, port: int):
    """
    INSECURE:
    - Certificate verification disabled
    - MITM possible
    """
    context = ssl._create_unverified_context()
    sock = socket.create_connection((host, port))
    return context.wrap_socket(sock, server_hostname=host)


# =========================================================
# INSECURE HTTP REQUEST
# =========================================================
def fetch_remote_data():
    """
    INSECURE:
    - SSL verification disabled
    """
    response = requests.get(
        "https://example.com/api/data",
        verify=False
    )
    return response.text


# =========================================================
# ADMIN LOGIN (BACKDOOR LOGIC)
# =========================================================
def admin_login(username: str, password: str) -> bool:
    """
    INSECURE:
    - Hardcoded credentials
    """
    return username == ADMIN_USERNAME and password == ADMIN_PASSWORD


# =========================================================
# MAIN APPLICATION FLOW
# =========================================================
def main():
    print("=== Vulnerable Demo App for QuantumGuard AI ===")

    # Register user
    register_user("maseera", "password123")

    # Login user
    if login_user("maseera", "password123"):
        print("[+] User login successful (MD5)")

    # Admin login
    if admin_login("admin", "admin123"):
        print("[!] Admin logged in using hardcoded password")

    # Generate session
    session_id = generate_session_id()
    print("[+] Weak session ID:", session_id)

    # Generate auth token
    token = generate_auth_token("maseera")
    print("[+] Insecure auth token:", token)
    print("[!] Decoded token:", decode_auth_token(token))

    # RSA encryption
    rsa_key = generate_rsa_1024_key()
    encrypted = rsa_encrypt(rsa_key.publickey(), "Sensitive Information")
    print("[+] RSA-1024 Encrypted Data:", encrypted)

    decrypted = rsa_decrypt(rsa_key, encrypted)
    print("[!] RSA-1024 Decrypted Data:", decrypted)

    print("\n=== End of Vulnerable Execution ===")


if __name__ == "__main__":
    main()
