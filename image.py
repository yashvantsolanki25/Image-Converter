import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image
import os

class ImageConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pro Image Converter")
        self.root.geometry("500x300")
        self.root.resizable(False, False)

        # Variables
        self.input_path = tk.StringVar()
        self.target_format = tk.StringVar(value="PNG")
        self.formats = ["PNG", "JPEG", "BMP", "WEBP", "TIFF"]

        # UI Layout
        self.create_widgets()

    def create_widgets(self):
        # Title
        tk.Label(self.root, text="Image Format Converter", font=("Arial", 16, "bold")).pack(pady=10)

        # File Selection Section
        file_frame = tk.Frame(self.root)
        file_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Entry(file_frame, textvariable=self.input_path, state='readonly', width=40).pack(side="left", padx=5)
        tk.Button(file_frame, text="Browse Image", command=self.load_file).pack(side="left")

        # Format Selection Section
        format_frame = tk.Frame(self.root)
        format_frame.pack(pady=10)
        
        tk.Label(format_frame, text="Select Target Format:").pack(side="left", padx=5)
        format_menu = ttk.Combobox(format_frame, textvariable=self.target_format, values=self.formats, state="readonly", width=10)
        format_menu.pack(side="left")

        # Convert Button
        tk.Button(self.root, text="Convert & Save As", command=self.convert_image, 
                  bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), padx=20, pady=10).pack(pady=20)

    def load_file(self):
        file_types = [("Image files", "*.jpg *.jpeg *.png *.bmp *.webp *.tiff")]
        path = filedialog.askopenfilename(title="Select an Image", filetypes=file_types)
        if path:
            self.input_path.set(path)

    def convert_image(self):
        input_file = self.input_path.get()
        if not input_file:
            messagebox.showwarning("Warning", "Please select an image first!")
            return

        target = self.target_format.get()
        
        # Ask user where to save the file
        output_file = filedialog.asksaveasfilename(
            defaultextension=f".{target.lower()}",
            filetypes=[(f"{target} files", f"*.{target.lower()}")],
            initialfile=f"converted_image.{target.lower()}"
        )

        if not output_file:
            return

        try:
            with Image.open(input_file) as img:
                # Handle transparency for formats that don't support it (like JPEG)
                if target in ["JPEG", "BMP"] and img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
                
                # Save with maximum quality settings
                img.save(
                    output_file, 
                    format=target, 
                    quality=100,      # Max quality for JPEGs/WEBP
                    subsampling=0,    # Prevents color bleeding in JPEGs
                    optimize=True     # Efficient encoding
                )
                
            messagebox.showinfo("Success", f"Image saved successfully at:\n{output_file}")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageConverterApp(root)
    root.mainloop()