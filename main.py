#!/usr/bin/env python3
"""
DES Encryption/Decryption Tool
A comprehensive DES implementation with additional features
"""

from Crypto.Cipher import DES
from Crypto.Random import get_random_bytes
import base64
import hashlib
import argparse
import sys

def pad(text):
    """PKCS7 padding for DES (8-byte blocks)"""
    padding_length = 8 - (len(text) % 8)
    padding = chr(padding_length) * padding_length
    return text + padding

def unpad(text):
    """Remove PKCS7 padding"""
    padding_length = text[-1]
    return text[:-padding_length]

def generate_key():
    """Generate a random 8-byte DES key"""
    return get_random_bytes(8)

def encrypt(plain_text, key):
    """Encrypt text using DES"""
    if len(key) != 8:
        raise ValueError("Key must be exactly 8 bytes")
    
    cipher = DES.new(key, DES.MODE_CBC)
    padded_text = pad(plain_text)
    encrypted = cipher.encrypt(padded_text.encode('utf-8'))
    return base64.b64encode(cipher.iv + encrypted).decode('utf-8')

def decrypt(encrypted_text, key):
    """Decrypt text using DES"""
    if len(key) != 8:
        raise ValueError("Key must be exactly 8 bytes")
    
    encrypted_data = base64.b64decode(encrypted_text)
    iv = encrypted_data[:8]
    encrypted = encrypted_data[8:]
    
    cipher = DES.new(key, DES.MODE_CBC, iv)
    decrypted = cipher.decrypt(encrypted)
    return unpad(decrypted.decode('utf-8'))

def derive_key_from_password(password):
    """Derive an 8-byte key from a password using SHA-256"""
    return hashlib.sha256(password.encode()).digest()[:8]

def main():
    parser = argparse.ArgumentParser(description='DES Encryption/Decryption Tool')
    parser.add_argument('--encrypt', '-e', action='store_true', help='Encrypt mode')
    parser.add_argument('--decrypt', '-d', action='store_true', help='Decrypt mode')
    parser.add_argument('--text', '-t', required=True, help='Text to encrypt/decrypt')
    parser.add_argument('--key', '-k', help='8-byte key or password')
    parser.add_argument('--password', '-p', help='Password to derive key from')
    
    args = parser.parse_args()
    
    try:
        if args.encrypt:
            if args.password:
                key = derive_key_from_password(args.password)
            elif args.key:
                key = args.key.encode()[:8]
            else:
                key = generate_key()
                print(f"Generated key: {base64.b64encode(key).decode('utf-8')}")
            
            encrypted = encrypt(args.text, key)
            print(f"Encrypted: {encrypted}")
            
        elif args.decrypt:
            if not (args.key or args.password):
                print("Error: Key or password required for decryption")
                sys.exit(1)
                
            if args.password:
                key = derive_key_from_password(args.password)
            else:
                key = args.key.encode()[:8]
                
            decrypted = decrypt(args.text, key)
            print(f"Decrypted: {decrypted}")
            
        else:
            print("Error: Specify --encrypt or --decrypt")
            sys.exit(1)
            
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
