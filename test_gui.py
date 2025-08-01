import tkinter as tk
from tkinter import ttk

def test_gui():
    root = tk.Tk()
    root.title("Test GUI")
    root.geometry("400x300")
    
    # Simple test
    label = ttk.Label(root, text="Testing Tkinter GUI")
    label.pack(pady=20)
    
    button = ttk.Button(root, text="Test Button", command=lambda: print("Button clicked!"))
    button.pack(pady=10)
    
    print("GUI window should appear now...")
    root.mainloop()

if __name__ == "__main__":
    test_gui() 