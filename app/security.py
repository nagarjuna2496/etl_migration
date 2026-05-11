import base64
from cryptography.fernet import Fernet
from flask import current_app

def _f(): return Fernet(base64.urlsafe_b64encode(current_app.config['SECRET_KEY'].encode().ljust(32,b'0')[:32]))
def encrypt_secret(v): return _f().encrypt(v.encode()).decode()
def decrypt_secret(v): return _f().decrypt(v.encode()).decode()
