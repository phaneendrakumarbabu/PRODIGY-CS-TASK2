# Image Encryption Tool

A simple GUI application for encrypting and decrypting images using pixel manipulation techniques.

## Features

- Load and display images
- Encrypt images using XOR operation and pixel swapping
- Decrypt images using the same key
- Save processed images
- Simple and intuitive user interface

## Requirements

- Python 3.6 or higher
- OpenCV
- NumPy
- Pillow (PIL Fork)
- Tkinter (usually comes with Python)

## Installation

1. Clone this repository or download the files
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python image_encryptor.py
   ```
2. Use the interface to:
   - Load an image
   - Set an encryption key (1-255)
   - Click "Encrypt" to encrypt the image
   - Click "Decrypt" to decrypt the image
   - Save the processed image

## How It Works

The encryption process uses two main techniques:
1. **XOR Operation**: Each pixel value is XORed with the encryption key
2. **Pixel Swapping**: Rows of pixels are swapped to further obfuscate the image

The decryption process reverses these operations in the opposite order.

## Notes

- The same key must be used for both encryption and decryption
- For best results, save encrypted images in lossless formats like PNG
- The tool supports both color and grayscale images
