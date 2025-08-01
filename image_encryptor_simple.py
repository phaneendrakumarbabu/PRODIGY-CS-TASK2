import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
from PIL import Image, ImageTk
import os

class SimpleImageEncryptor:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Encryptor")
        self.root.geometry("1000x700")
        self.root.configure(bg='#2c3e50')
        
        # Encryption key
        self.key = 150
        
        # Initialize variables
        self.original_image = None
        self.processed_image = None
        self.image_path = ""
        
        # Create GUI
        self.setup_gui()
    
    def setup_gui(self):
        # Main frame
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(main_frame, 
                              text="🔐 Image Encryptor", 
                              font=('Arial', 20, 'bold'),
                              bg='#2c3e50', fg='white')
        title_label.pack(pady=(0, 20))
        
        # Control panel
        control_frame = tk.Frame(main_frame, bg='#34495e', relief='raised', bd=2)
        control_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Buttons
        btn_frame = tk.Frame(control_frame, bg='#34495e')
        btn_frame.pack(pady=15)
        
        # Load button
        load_btn = tk.Button(btn_frame, 
                            text="📂 Load Image", 
                            command=self.load_image,
                            bg='#3498db', fg='white',
                            font=('Arial', 10, 'bold'),
                            relief='flat', padx=20, pady=5)
        load_btn.pack(side=tk.LEFT, padx=5)
        
        # Encrypt button
        encrypt_btn = tk.Button(btn_frame, 
                               text="🔒 Encrypt", 
                               command=self.encrypt_image,
                               bg='#27ae60', fg='white',
                               font=('Arial', 10, 'bold'),
                               relief='flat', padx=20, pady=5)
        encrypt_btn.pack(side=tk.LEFT, padx=5)
        
        # Decrypt button
        decrypt_btn = tk.Button(btn_frame, 
                               text="🔓 Decrypt", 
                               command=self.decrypt_image,
                               bg='#f39c12', fg='white',
                               font=('Arial', 10, 'bold'),
                               relief='flat', padx=20, pady=5)
        decrypt_btn.pack(side=tk.LEFT, padx=5)
        
        # Save button
        save_btn = tk.Button(btn_frame, 
                            text="💾 Save", 
                            command=self.save_image,
                            bg='#9b59b6', fg='white',
                            font=('Arial', 10, 'bold'),
                            relief='flat', padx=20, pady=5)
        save_btn.pack(side=tk.LEFT, padx=5)
        
        # Key control
        key_frame = tk.Frame(control_frame, bg='#34495e')
        key_frame.pack(pady=10)
        
        key_label = tk.Label(key_frame, 
                            text="Encryption Key (1-255):", 
                            bg='#34495e', fg='white',
                            font=('Arial', 10))
        key_label.pack(side=tk.LEFT, padx=10)
        
        self.key_var = tk.StringVar(value=str(self.key))
        key_spinbox = tk.Spinbox(key_frame, 
                                 from_=1, to=255, 
                                 textvariable=self.key_var, 
                                 width=8,
                                 font=('Arial', 10))
        key_spinbox.pack(side=tk.LEFT, padx=5)
        
        # Key slider
        self.key_slider = tk.Scale(key_frame, 
                                   from_=1, to=255, 
                                   orient=tk.HORIZONTAL,
                                   variable=self.key_var,
                                   bg='#34495e', fg='white',
                                   highlightbackground='#34495e',
                                   troughcolor='#ecf0f1',
                                   activebackground='#3498db',
                                   length=200)
        self.key_slider.pack(side=tk.LEFT, padx=10)
        
        # Image display area
        image_frame = tk.Frame(main_frame, bg='#34495e', relief='raised', bd=2)
        image_frame.pack(fill=tk.BOTH, expand=True)
        
        # Original image
        original_frame = tk.LabelFrame(image_frame, text="📷 Original Image", 
                                      bg='#34495e', fg='white',
                                      font=('Arial', 12, 'bold'))
        original_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.original_label = tk.Label(original_frame, 
                                      text="No image loaded",
                                      bg='#34495e', fg='white',
                                      font=('Arial', 12))
        self.original_label.pack(expand=True)
        
        # Processed image
        processed_frame = tk.LabelFrame(image_frame, text="🖼️ Processed Image", 
                                       bg='#34495e', fg='white',
                                       font=('Arial', 12, 'bold'))
        processed_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.processed_label = tk.Label(processed_frame, 
                                       text="No processed image",
                                       bg='#34495e', fg='white',
                                       font=('Arial', 12))
        self.processed_label.pack(expand=True)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready to encrypt images")
        
        status_bar = tk.Label(main_frame, 
                             textvariable=self.status_var,
                             bg='#2c3e50', fg='white',
                             font=('Arial', 10),
                             relief='sunken', bd=1)
        status_bar.pack(fill=tk.X, pady=(10, 0))
    
    def load_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Image to Load",
            filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.tif;*.tiff")]
        )
        if file_path:
            try:
                self.image_path = file_path
                self.original_image = cv2.imread(file_path)
                if self.original_image is None:
                    raise Exception("Failed to load image")
                
                self.processed_image = self.original_image.copy()
                self.update_image_displays()
                
                filename = os.path.basename(file_path)
                self.status_var.set(f"✅ Loaded: {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image: {str(e)}")
    
    def update_image_displays(self):
        if self.original_image is not None:
            # Display original image
            original_display = self.prepare_image_for_display(self.original_image)
            self.original_label.configure(image=original_display)
            self.original_label.image = original_display
            
            # Display processed image
            if self.processed_image is not None:
                processed_display = self.prepare_image_for_display(self.processed_image)
                self.processed_label.configure(image=processed_display)
                self.processed_label.image = processed_display
    
    def prepare_image_for_display(self, image):
        # Convert BGR to RGB for display
        if len(image.shape) == 3 and image.shape[2] == 3:
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        else:
            image_rgb = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
        
        # Convert to PhotoImage
        pil_image = Image.fromarray(image_rgb)
        # Resize for display (maintain aspect ratio)
        max_size = (350, 350)
        pil_image.thumbnail(max_size, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(pil_image)
    
    def encrypt_image(self):
        if self.original_image is None:
            messagebox.showwarning("Warning", "Please load an image first!")
            return
        
        try:
            self.key = int(self.key_var.get())
            if not (1 <= self.key <= 255):
                raise ValueError("Key must be between 1 and 255")
            
            # Make a copy of the original image
            self.processed_image = self.original_image.copy()
            
            # Get image dimensions
            height, width = self.processed_image.shape[:2]
            
            # Method 1: XOR each pixel with the key
            for y in range(height):
                for x in range(width):
                    if len(self.processed_image.shape) == 3:  # Color image
                        for c in range(3):  # For each channel (BGR)
                            self.processed_image[y, x, c] ^= self.key
                    else:  # Grayscale
                        self.processed_image[y, x] ^= self.key
            
            # Method 2: Swap pixels (simple row swapping)
            for y in range(0, height - 1, 2):
                self.processed_image[[y, y+1]] = self.processed_image[[y+1, y]]
            
            self.update_image_displays()
            self.status_var.set("🔒 Image encrypted successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def decrypt_image(self):
        if self.processed_image is None:
            messagebox.showwarning("Warning", "No processed image to decrypt!")
            return
        
        try:
            self.key = int(self.key_var.get())
            if not (1 <= self.key <= 255):
                raise ValueError("Key must be between 1 and 255")
            
            # Make a copy of the processed image
            temp_image = self.processed_image.copy()
            
            # Get image dimensions
            height, width = temp_image.shape[:2]
            
            # Reverse the pixel swapping first (Method 2)
            for y in range(0, height - 1, 2):
                temp_image[[y, y+1]] = temp_image[[y+1, y]]
            
            # Reverse the XOR operation (Method 1)
            for y in range(height):
                for x in range(width):
                    if len(temp_image.shape) == 3:  # Color image
                        for c in range(3):  # For each channel (BGR)
                            temp_image[y, x, c] ^= self.key
                    else:  # Grayscale
                        temp_image[y, x] ^= self.key
            
            self.processed_image = temp_image
            self.update_image_displays()
            self.status_var.set("🔓 Image decrypted successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def save_image(self):
        if self.processed_image is None:
            messagebox.showwarning("Warning", "No processed image to save!")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save Processed Image",
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                cv2.imwrite(file_path, self.processed_image)
                filename = os.path.basename(file_path)
                self.status_var.set(f"💾 Image saved successfully: {filename}")
                messagebox.showinfo("Success", f"Image saved successfully!\nLocation: {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save image: {str(e)}")

def main():
    root = tk.Tk()
    app = SimpleImageEncryptor(root)
    root.mainloop()

if __name__ == "__main__":
    main() 