#!/usr/bin/env python3
"""
DES Encryption GUI Application
A simple graphical interface for DES encryption and decryption
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from des_utils import DESEncryption, DESKeyManager
import base64
import os

class DESGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("DES Encryption Tool")
        self.root.geometry("600x500")
        
        self.des = DESEncryption()
        
        self.create_widgets()
        
    def create_widgets(self):
        # Notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Text Encryption Tab
        text_frame = ttk.Frame(notebook)
        notebook.add(text_frame, text="Text Encryption")
        self.create_text_tab(text_frame)
        
        # File Encryption Tab
        file_frame = ttk.Frame(notebook)
        notebook.add(file_frame, text="File Encryption")
        self.create_file_tab(file_frame)
        
        # Key Management Tab
        key_frame = ttk.Frame(notebook)
        notebook.add(key_frame, text="Key Management")
        self.create_key_tab(key_frame)
        
    def create_text_tab(self, parent):
        # Key section
        key_frame = ttk.LabelFrame(parent, text="Key Management", padding=10)
        key_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(key_frame, text="Current Key:").grid(row=0, column=0, sticky='w')
        self.key_label = ttk.Label(key_frame, text=self.des.get_key_base64())
        self.key_label.grid(row=0, column=1, sticky='w')
        
        ttk.Button(key_frame, text="Generate New Key", 
                  command=self.generate_new_key).grid(row=0, column=2, padx=5)
        
        # Input section
        input_frame = ttk.LabelFrame(parent, text="Text Input", padding=10)
        input_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Enter text:").pack(anchor='w')
        self.text_input = tk.Text(input_frame, height=5)
        self.text_input.pack(fill='both', expand=True)
        
        # Buttons
        button_frame = ttk.Frame(input_frame)
        button_frame.pack(fill='x', pady=5)
        
        ttk.Button(button_frame, text="Encrypt", 
                  command=self.encrypt_text).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Decrypt", 
                  command=self.decrypt_text).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Clear", 
                  command=self.clear_text).pack(side='left', padx=5)
        
        # Output section
        output_frame = ttk.LabelFrame(parent, text="Result", padding=10)
        output_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.text_output = tk.Text(output_frame, height=5)
        self.text_output.pack(fill='both', expand=True)
        
    def create_file_tab(self, parent):
        # File selection
        file_frame = ttk.LabelFrame(parent, text="File Operations", padding=10)
        file_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(file_frame, text="Input File:").grid(row=0, column=0, sticky='w')
        self.input_file_var = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.input_file_var, width=50).grid(row=0, column=1, padx=5)
        ttk.Button(file_frame, text="Browse", 
                  command=self.browse_input_file).grid(row=0, column=2)
        
        ttk.Label(file_frame, text="Output File:").grid(row=1, column=0, sticky='w')
        self.output_file_var = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.output_file_var, width=50).grid(row=1, column=1, padx=5)
        ttk.Button(file_frame, text="Browse", 
                  command=self.browse_output_file).grid(row=1, column=2)
        
        # Buttons
        button_frame = ttk.Frame(file_frame)
        button_frame.grid(row=2, column=0, columnspan=3, pady=10)
        
        ttk.Button(button_frame, text="Encrypt File", 
                  command=self.encrypt_file).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Decrypt File", 
                  command=self.decrypt_file).pack(side='left', padx=5)
        
    def create_key_tab(self, parent):
        # Key display
        key_frame = ttk.LabelFrame(parent, text="Current Key", padding=10)
        key_frame.pack(fill='x', padx=5, pady=5)
        
        self.key_display = tk.Text(key_frame, height=3)
        self.key_display.pack(fill='x')
        self.update_key_display()
        
        # Key operations
        ops_frame = ttk.LabelFrame(parent, text="Key Operations", padding=10)
        ops_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Button(ops_frame, text="Generate New Key", 
                  command=self.generate_new_key).pack(pady=2)
        ttk.Button(ops_frame, text="Save Key to File", 
                  command=self.save_key).pack(pady=2)
        ttk.Button(ops_frame, text="Load Key from File", 
                  command=self.load_key).pack(pady=2)
        
        # Password-based key
        pass_frame = ttk.LabelFrame(parent, text="Password-based Key", padding=10)
        pass_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(pass_frame, text="Password:").pack()
        self.password_entry = ttk.Entry(pass_frame, show="*")
        self.password_entry.pack()
        
        ttk.Button(pass_frame, text="Generate Key from Password", 
                  command=self.generate_key_from_password).pack(pady=5)
        
    def generate_new_key(self):
        self.des = DESEncryption()
        self.update_key_display()
        self.key_label.config(text=self.des.get_key_base64())
        messagebox.showinfo("Key Generated", "New key generated successfully!")
        
    def update_key_display(self):
        self.key_display.delete(1.0, tk.END)
        self.key_display.insert(1.0, f"Base64: {self.des.get_key_base64()}\n")
        self.key_display.insert(tk.END, f"Hex: {self.des.get_key().hex()}\n")
        
    def encrypt_text(self):
        try:
            text = self.text_input.get(1.0, tk.END).strip()
            if not text:
                messagebox.showwarning("Warning", "Please enter text to encrypt")
                return
                
            encrypted = self.des.encrypt_text(text)
            self.text_output.delete(1.0, tk.END)
            self.text_output.insert(1.0, encrypted)
            
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
            
    def decrypt_text(self):
        try:
            text = self.text_input.get(1.0, tk.END).strip()
            if not text:
                messagebox.showwarning("Warning", "Please enter text to decrypt")
                return
                
            decrypted = self.des.decrypt_text(text)
            self.text_output.delete(1.0, tk.END)
            self.text_output.insert(1.0, decrypted)
            
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
            
    def clear_text(self):
        self.text_input.delete(1.0, tk.END)
        self.text_output.delete(1.0, tk.END)
        
    def browse_input_file(self):
        filename = filedialog.askopenfilename()
        if filename:
            self.input_file_var.set(filename)
            
    def browse_output_file(self):
        filename = filedialog.asksaveasfilename()
        if filename:
            self.output_file_var.set(filename)
            
    def encrypt_file(self):
        try:
            input_file = self.input_file_var.get()
            output_file = self.output_file_var.get()
            
            if not input_file or not output_file:
                messagebox.showwarning("Warning", "Please select input and output files")
                return
                
            self.des.encrypt_file(input_file, output_file)
            messagebox.showinfo("Success", "File encrypted successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"File encryption failed: {str(e)}")
            
    def decrypt_file(self):
        try:
            input_file = self.input_file_var.get()
            output_file = self.output_file_var.get()
            
            if not input_file or not output_file:
                messagebox.showwarning("Warning", "Please select input and output files")
                return
                
            self.des.decrypt_file(input_file, output_file)
            messagebox.showinfo("Success", "File decrypted successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"File decryption failed: {str(e)}")
            
    def save_key(self):
        try:
            filename = filedialog.asksaveasfilename(defaultextension=".key")
            if filename:
                DESKeyManager.save_key(self.des.get_key(), filename)
                messagebox.showinfo("Success", f"Key saved to {filename}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save key: {str(e)}")
            
    def load_key(self):
        try:
            filename = filedialog.askopenfilename(filetypes=[("Key files", "*.key")])
            if filename:
                key = DESKeyManager.load_key(filename)
                self.des.set_key(key)
                self.update_key_display()
                self.key_label.config(text=self.des.get_key_base64())
                messagebox.showinfo("Success", f"Key loaded from {filename}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load key: {str(e)}")
            
    def generate_key_from_password(self):
        try:
            password = self.password_entry.get()
            if not password:
                messagebox.showwarning("Warning", "Please enter a password")
                return
                
            key = self.des.generate_password_key(password)
            self.des.set_key(key)
            self.update_key_display()
            self.key_label.config(text=self.des.get_key_base64())
            messagebox.showinfo("Success", "Key generated from password")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate key: {str(e)}")

def main():
    root = tk.Tk()
    app = DESGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
