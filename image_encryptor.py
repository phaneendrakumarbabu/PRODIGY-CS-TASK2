import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
from PIL import Image, ImageTk
import os

class ModernImageEncryptor:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Image Encryptor")
        self.root.geometry("1200x800")
        self.root.configure(bg='#2c3e50')
        
        # Set modern theme
        self.setup_modern_theme()
        
        # Encryption key
        self.key = 150
        
        # Initialize variables
        self.original_image = None
        self.processed_image = None
        self.image_path = ""
        
        # Create modern GUI
        self.setup_modern_gui()
    
    def setup_modern_theme(self):
        # Configure modern colors
        style = ttk.Style()
        style.theme_use('clam')
        
        # Define modern color scheme
        self.colors = {
            'bg_dark': '#2c3e50',
            'bg_medium': '#34495e',
            'bg_light': '#ecf0f1',
            'accent': '#3498db',
            'success': '#27ae60',
            'warning': '#f39c12',
            'danger': '#e74c3c',
            'text_light': '#ffffff',
            'text_dark': '#2c3e50'
        }
        
        # Configure styles
        style.configure('Modern.TFrame', background=self.colors['bg_dark'])
        style.configure('Card.TFrame', background=self.colors['bg_medium'], relief='flat')
        style.configure('Modern.TButton', 
                       background=self.colors['accent'],
                       foreground=self.colors['text_light'],
                       borderwidth=0,
                       focuscolor='none',
                       font=('Segoe UI', 10, 'bold'))
        style.map('Modern.TButton',
                 background=[('active', self.colors['accent']),
                           ('pressed', self.colors['accent'])])
        
        style.configure('Success.TButton',
                       background=self.colors['success'],
                       foreground=self.colors['text_light'],
                       borderwidth=0,
                       font=('Segoe UI', 10, 'bold'))
        
        style.configure('Warning.TButton',
                       background=self.colors['warning'],
                       foreground=self.colors['text_light'],
                       borderwidth=0,
                       font=('Segoe UI', 10, 'bold'))
        
        style.configure('Modern.TLabel',
                       background=self.colors['bg_dark'],
                       foreground=self.colors['text_light'],
                       font=('Segoe UI', 10))
        
        style.configure('Title.TLabel',
                       background=self.colors['bg_dark'],
                       foreground=self.colors['text_light'],
                       font=('Segoe UI', 16, 'bold'))
        
        style.configure('Subtitle.TLabel',
                       background=self.colors['bg_dark'],
                       foreground=self.colors['text_light'],
                       font=('Segoe UI', 12))
        
        style.configure('Modern.TSpinbox',
                       fieldbackground=self.colors['bg_light'],
                       background=self.colors['bg_light'],
                       foreground=self.colors['text_dark'],
                       font=('Segoe UI', 10))
    
    def setup_modern_gui(self):
        # Main container
        main_container = ttk.Frame(self.root, style='Modern.TFrame')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        self.create_header(main_container)
        
        # Content area
        content_frame = ttk.Frame(main_container, style='Modern.TFrame')
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        # Left panel - Controls
        self.create_control_panel(content_frame)
        
        # Right panel - Image display
        self.create_image_panel(content_frame)
        
        # Status bar
        self.create_status_bar(main_container)
    
    def create_header(self, parent):
        header_frame = ttk.Frame(parent, style='Modern.TFrame')
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Title
        title_label = ttk.Label(header_frame, 
                               text="🔐 Modern Image Encryptor", 
                               style='Title.TLabel')
        title_label.pack()
        
        # Subtitle
        subtitle_label = ttk.Label(header_frame, 
                                  text="Secure image encryption with pixel manipulation", 
                                  style='Subtitle.TLabel')
        subtitle_label.pack(pady=(5, 0))
    
    def create_control_panel(self, parent):
        # Left panel for controls
        control_frame = ttk.Frame(parent, style='Card.TFrame')
        control_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 20))
        control_frame.configure(width=300)
        control_frame.pack_propagate(False)
        
        # Control sections
        self.create_file_controls(control_frame)
        self.create_encryption_controls(control_frame)
        self.create_action_controls(control_frame)
        self.create_info_panel(control_frame)
    
    def create_file_controls(self, parent):
        # File operations section
        file_frame = ttk.LabelFrame(parent, text="📁 File Operations", 
                                   style='Card.TFrame', padding=15)
        file_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Load button
        load_btn = ttk.Button(file_frame, 
                             text="📂 Load Image", 
                             command=self.load_image,
                             style='Modern.TButton')
        load_btn.pack(fill=tk.X, pady=(0, 10))
        
        # File info
        self.file_info_label = ttk.Label(file_frame, 
                                        text="No image loaded",
                                        style='Modern.TLabel',
                                        wraplength=250)
        self.file_info_label.pack()
    
    def create_encryption_controls(self, parent):
        # Encryption settings section
        encrypt_frame = ttk.LabelFrame(parent, text="🔑 Encryption Settings", 
                                      style='Card.TFrame', padding=15)
        encrypt_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Key control
        key_frame = ttk.Frame(encrypt_frame)
        key_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(key_frame, text="Encryption Key:", 
                 style='Modern.TLabel').pack(anchor=tk.W)
        
        key_input_frame = ttk.Frame(key_frame)
        key_input_frame.pack(fill=tk.X, pady=(5, 0))
        
        self.key_var = tk.StringVar(value=str(self.key))
        key_spinbox = ttk.Spinbox(key_input_frame, 
                                  from_=1, to=255, 
                                  textvariable=self.key_var, 
                                  width=8,
                                  style='Modern.TSpinbox')
        key_spinbox.pack(side=tk.LEFT)
        
        # Key slider
        self.key_slider = tk.Scale(key_input_frame, 
                                   from_=1, to=255, 
                                   orient=tk.HORIZONTAL,
                                   variable=self.key_var,
                                   bg=self.colors['bg_medium'],
                                   fg=self.colors['text_light'],
                                   highlightbackground=self.colors['bg_medium'],
                                   troughcolor=self.colors['bg_light'],
                                   activebackground=self.colors['accent'])
        self.key_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        
        # Key preview
        self.key_preview_label = ttk.Label(encrypt_frame, 
                                          text=f"Current Key: {self.key}",
                                          style='Modern.TLabel')
        self.key_preview_label.pack()
        
        # Bind key changes
        self.key_var.trace('w', self.update_key_preview)
    
    def create_action_controls(self, parent):
        # Action buttons section
        action_frame = ttk.LabelFrame(parent, text="⚡ Actions", 
                                     style='Card.TFrame', padding=15)
        action_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Encrypt button
        encrypt_btn = ttk.Button(action_frame, 
                                text="🔒 Encrypt Image", 
                                command=self.encrypt_image,
                                style='Success.TButton')
        encrypt_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Decrypt button
        decrypt_btn = ttk.Button(action_frame, 
                                text="🔓 Decrypt Image", 
                                command=self.decrypt_image,
                                style='Warning.TButton')
        decrypt_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Save button
        save_btn = ttk.Button(action_frame, 
                              text="💾 Save Image", 
                              command=self.save_image,
                              style='Modern.TButton')
        save_btn.pack(fill=tk.X)
    
    def create_info_panel(self, parent):
        # Information panel
        info_frame = ttk.LabelFrame(parent, text="ℹ️ Information", 
                                   style='Card.TFrame', padding=15)
        info_frame.pack(fill=tk.X)
        
        info_text = """
🔐 This tool uses XOR encryption with pixel manipulation for image obfuscation.

📝 How it works:
• XOR each pixel with encryption key
• Swap adjacent pixel rows
• Reverse process for decryption

⚠️ Note: This is for demonstration purposes only.
        """
        
        info_label = ttk.Label(info_frame, 
                              text=info_text,
                              style='Modern.TLabel',
                              justify=tk.LEFT,
                              wraplength=250)
        info_label.pack()
    
    def create_image_panel(self, parent):
        # Right panel for image display
        image_frame = ttk.Frame(parent, style='Card.TFrame')
        image_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Image display area
        display_frame = ttk.Frame(image_frame, style='Card.TFrame')
        display_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Original image section
        original_frame = ttk.LabelFrame(display_frame, text="📷 Original Image", 
                                       style='Card.TFrame', padding=10)
        original_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.original_label = ttk.Label(original_frame, 
                                       text="No image loaded",
                                       style='Modern.TLabel')
        self.original_label.pack(expand=True)
        
        # Processed image section
        processed_frame = ttk.LabelFrame(display_frame, text="🖼️ Processed Image", 
                                        style='Card.TFrame', padding=10)
        processed_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        self.processed_label = ttk.Label(processed_frame, 
                                        text="No processed image",
                                        style='Modern.TLabel')
        self.processed_label.pack(expand=True)
    
    def create_status_bar(self, parent):
        # Modern status bar
        status_frame = ttk.Frame(parent, style='Card.TFrame')
        status_frame.pack(fill=tk.X, pady=(20, 0))
        
        self.status_var = tk.StringVar()
        self.status_var.set("Ready to encrypt images")
        
        status_label = ttk.Label(status_frame, 
                                textvariable=self.status_var,
                                style='Modern.TLabel',
                                padding=(10, 5))
        status_label.pack(fill=tk.X)
    
    def update_key_preview(self, *args):
        try:
            key_value = int(self.key_var.get())
            self.key_preview_label.configure(text=f"Current Key: {key_value}")
        except ValueError:
            pass
    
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
                
                # Update file info
                filename = os.path.basename(file_path)
                size = self.original_image.shape
                self.file_info_label.configure(
                    text=f"📄 {filename}\n📏 Size: {size[1]}x{size[0]}\n🎨 Channels: {size[2] if len(size) > 2 else 1}"
                )
                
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
        max_size = (400, 400)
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
    app = ModernImageEncryptor(root)
    root.mainloop()

if __name__ == "__main__":
    main()
