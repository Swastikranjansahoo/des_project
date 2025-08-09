# DES Encryption Tool

A comprehensive Python-based DES (Data Encryption Standard) encryption and decryption toolkit using PyCryptodome library.

## Features

- **Text Encryption**: Encrypt and decrypt text messages using DES algorithm
- **File Encryption**: Encrypt and decrypt entire files
- **Key Management**: Generate, save, and load encryption keys
- **Password-based Keys**: Derive keys from passwords
- **Multiple Interfaces**: Command-line, GUI, and utility modules
- **Base64 encoding** for encrypted output
- **CBC Mode** for enhanced security

## Project Structure

```
des-encryption-tool/
├── des_project.py          # Original CLI tool
├── main.py                 # Enhanced CLI tool with argparse
├── des_utils.py            # Utility functions and classes
├── gui_app.py              # Graphical user interface
├── README.md               # Documentation
├── requirements.txt        # Dependencies
└── .gitignore             # Git ignore rules
```

## Requirements

- Python 3.x
- PyCryptodome library
- tkinter (for GUI - usually included with Python)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Swastikranjansahoo/des-encryption-tool.git
cd des-encryption-tool
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### 1. Original CLI Tool
```bash
python des_project.py
```

### 2. Enhanced CLI Tool
```bash
# Encrypt text
python main.py --encrypt --text "Hello World" --key "12345678"

# Decrypt text
python main.py --decrypt --text "encrypted_base64" --key "12345678"

# Use password-based key
python main.py --encrypt --text "Hello World" --password "mypassword"
```

### 3. GUI Application
```bash
python gui_app.py
```

### 4. Using Utility Classes
```python
from des_utils import DESEncryption

# Create encryption instance
des = DESEncryption()

# Encrypt text
encrypted = des.encrypt_text("Hello World")

# Decrypt text
decrypted = des.decrypt_text(encrypted)
```

## Features by Module

### des_project.py
- Simple CLI interface
- Basic text encryption/decryption
- Random key generation

### main.py
- Advanced CLI with argparse
- File encryption support
- Password-based key derivation
- Multiple encryption modes

### des_utils.py
- DESEncryption class for easy usage
- File encryption/decryption
- Key management utilities
- Password-based key generation
- Comprehensive error handling

### gui_app.py
- User-friendly graphical interface
- Text and file encryption tabs
- Key management features
- Real-time feedback

## Security Note

This tool is for educational purposes. DES is considered cryptographically weak by modern standards. For production use, consider AES or other modern encryption algorithms.

## Examples

### Basic Text Encryption
```python
from des_utils import DESEncryption

des = DESEncryption()
encrypted = des.encrypt_text("Hello World")
decrypted = des.decrypt_text(encrypted)
print(f"Original: Hello World")
print(f"Encrypted: {encrypted}")
print(f"Decrypted: {decrypted}")
```

### File Encryption
```python
from des_utils import DESEncryption

des = DESEncryption()
des.encrypt_file("input.txt", "encrypted.enc")
des.decrypt_file("encrypted.enc", "decrypted.txt")
```

### Password-based Encryption
```python
from des_utils import DESEncryption

des = DESEncryption()
key = des.generate_password_key("mypassword")
des.set_key(key)
```

## License

This project is open source and available under the MIT License.
