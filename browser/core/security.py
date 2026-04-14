import hashlib
import hmac
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64

class SecurityManager:
    def __init__(self, encryption_key=None):
        if encryption_key:
            self.key = encryption_key.encode() if isinstance(encryption_key, str) else encryption_key
        else:
            self.key = Fernet.generate_key()
        self.cipher_suite = Fernet(self.key)
    
    def encrypt_data(self, data):
        """Encrypt data using Fernet encryption"""
        if isinstance(data, str):
            data = data.encode()
        return self.cipher_suite.encrypt(data)
    
    def decrypt_data(self, encrypted_data):
        """Decrypt data using Fernet encryption"""
        return self.cipher_suite.decrypt(encrypted_data).decode()
    
    def generate_hash(self, data):
        """Generate SHA-256 hash of data"""
        if isinstance(data, str):
            data = data.encode()
        return hashlib.sha256(data).hexdigest()
    
    def verify_hash(self, data, hash_value):
        """Verify data against a hash"""
        return self.generate_hash(data) == hash_value
    
    def generate_hmac(self, key, message):
        """Generate HMAC for message authentication"""
        if isinstance(key, str):
            key = key.encode()
        if isinstance(message, str):
            message = message.encode()
        return hmac.new(key, message, hashlib.sha256).hexdigest()
    
    def verify_hmac(self, key, message, hmac_value):
        """Verify HMAC for message authentication"""
        return hmac.compare_digest(self.generate_hmac(key, message), hmac_value)