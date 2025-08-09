from Crypto.Cipher import DES
from Crypto.Random import get_random_bytes
import base64

# Padding function (DES requires 8-byte blocks)
def pad(text):
    while len(text) % 8 != 0:
        text += ' '
    return text

# Encrypt function
def encrypt(plain_text, key):
    des = DES.new(key, DES.MODE_ECB)
    padded_text = pad(plain_text)
    encrypted_text = des.encrypt(padded_text.encode('utf-8'))
    return base64.b64encode(encrypted_text).decode('utf-8')

# Decrypt function
def decrypt(encrypted_text, key):
    des = DES.new(key, DES.MODE_ECB)
    encrypted_bytes = base64.b64decode(encrypted_text)
    decrypted_text = des.decrypt(encrypted_bytes).decode('utf-8').rstrip()
    return decrypted_text

# Main program
def main():
    print("=== Simple DES Encryption/Decryption ===")
    
    message = input("Enter a message to encrypt: ")
    
    # Key must be 8 bytes for DES
    key = get_random_bytes(8)
    print(f"\nGenerated DES Key (Base64): {base64.b64encode(key).decode('utf-8')}")

    encrypted = encrypt(message, key)
    print(f"\nEncrypted (Base64): {encrypted}")

    decrypted = decrypt(encrypted, key)
    print(f"\nDecrypted: {decrypted}")

if __name__ == "__main__":
    main()
