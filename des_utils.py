"""
DES Utilities Module
Contains utility functions for DES encryption/decryption operations
"""

from Crypto.Cipher import DES
from Crypto.Random import get_random_bytes
import base64
import hashlib
import os

class DESEncryption:
    """A class for handling DES encryption and decryption operations"""
    
    def __init__(self, key=None):
        """Initialize DES encryption with optional key"""
        if key is None:
            self.key = get_random_bytes(8)
        else:
            if len(key) != 8:
                raise ValueError("Key must be exactly 8 bytes")
            self.key = key
    
    def generate_key(self):
        """Generate a new random 8-byte key"""
        return get_random_bytes(8)
    
    def set_key(self, key):
        """Set a new key for encryption/decryption"""
        if len(key) != 8:
            raise ValueError("Key must be exactly 8 bytes")
        self.key = key
    
    def get_key(self):
        """Get the current key"""
        return self.key
    
    def get_key_base64(self):
        """Get the current key as base64 string"""
        return base64.b64encode(self.key).decode('utf-8')
    
    def encrypt_file(self, input_file, output_file):
        """Encrypt a file using DES"""
        cipher = DES.new(self.key, DES.MODE_CBC)
        
        with open(input_file, 'rb') as f:
            plaintext = f.read()
        
        # Pad the data
        padding_length = 8 - (len(plaintext) % 8)
        padding = bytes([padding_length] * padding_length)
        padded_data = plaintext + padding
        
        encrypted_data = cipher.encrypt(padded_data)
        
        with open(output_file, 'wb') as f:
            f.write(cipher.iv + encrypted_data)
    
    def decrypt_file(self, input_file, output_file):
        """Decrypt a file using DES"""
        with open(input_file, 'rb') as f:
            data = f.read()
        
        iv = data[:8]
        encrypted_data = data[8:]
        
        cipher = DES.new(self.key, DES.MODE_CBC, iv)
        decrypted_data = cipher.decrypt(encrypted_data)
        
        # Remove padding
        padding_length = decrypted_data[-1]
        decrypted_data = decrypted_data[:-padding_length]
        
        with open(output_file, 'wb') as f:
            f.write(decrypted_data)
    
    def encrypt_text(self, text):
        """Encrypt text using DES"""
        cipher = DES.new(self.key, DES.MODE_CBC)
        padded_text = self._pad_text(text)
        encrypted = cipher.encrypt(padded_text.encode('utf-8'))
        return base64.b64encode(cipher.iv + encrypted).decode('utf-8')
    
    def decrypt_text(self, encrypted_text):
        """Decrypt text using DES"""
        encrypted_data = base64.b64decode(encrypted_text)
        iv = encrypted_data[:8]
        encrypted = encrypted_data[8:]
        
        cipher = DES.new(self.key, DES.MODE_CBC, iv)
        decrypted = cipher.decrypt(encrypted)
        return self._unpad_text(decrypted.decode('utf-8'))
    
    def _pad_text(self, text):
        """Apply PKCS7 padding"""
        padding_length = 8 - (len(text) % 8)
        padding = chr(padding_length) * padding_length
        return text + padding
    
    def _unpad_text(self, text):
        """Remove PKCS7 padding"""
        padding_length = ord(text[-1])
        return text[:-padding_length]
    
    @staticmethod
    def derive_key_from_password(password):
        """Derive an 8-byte key from a password"""
        return hashlib.sha256(password.encode()).digest()[:8]
    
    @staticmethod
    def validate_key(key):
        """Validate if a key is valid for DES"""
        return len(key) == 8
    
    @staticmethod
    def generate_password_key(password):
        """Generate a key from a password string"""
        return hashlib.sha256(password.encode()).digest()[:8]

class DESKeyManager:
    """Manage DES keys and key storage"""
    
    @staticmethod
    def save_key(key, filename):
        """Save a key to a file"""
        with open(filename, 'wb') as f:
            f.write(key)
    
    @staticmethod
    def load_key(filename):
        """Load a key from a file"""
        with open(filename, 'rb') as f:
            return f.read()
    
    @staticmethod
    def save_key_base64(key, filename):
        """Save a key as base64 string"""
        with open(filename, 'w') as f:
            f.write(base64.b64encode(key).decode('utf-8'))
    
    @staticmethod
    def load_key_base64(filename):
        """Load a key from base64 string"""
        with open(filename, 'r') as f:
            return base64.b64decode(f.read())

def test_des():
    """Test DES encryption and decryption"""
    des = DESEncryption()
    
    # Test text encryption
    original_text = "Hello, World! This is a test message."
    encrypted = des.encrypt_text(original_text)
    decrypted = des.decrypt_text(encrypted)
    
    print("Text Encryption Test:")
    print(f"Original: {original_text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Match: {original_text == decrypted}")
    
    # Test file encryption
    test_file = "test.txt"
    encrypted_file = "test.enc"
    decrypted_file = "test_decrypted.txt"
    
    # Create test file
    with open(test_file, 'w') as f:
        f.write("This is a test file for DES encryption.")
    
    # Encrypt file
    des.encrypt_file(test_file, encrypted_file)
    
    # Decrypt file
    des.decrypt_file(encrypted_file, decrypted_file)
    
    # Verify
    with open(test_file, 'r') as f:
        original = f.read()
    with open(decrypted_file, 'r') as f:
        decrypted = f.read()
    
    print("\nFile Encryption Test:")
    print(f"Original: {original}")
    print(f"Decrypted: {decrypted}")
    print(f"Match: {original == decrypted}")
    
    # Clean up
    os.remove(test_file)
    os.remove(encrypted_file)
    os.remove(decrypted_file)

if __name__ == "__main__":
    test_des()
