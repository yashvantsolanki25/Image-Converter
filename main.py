import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image
import os

class ImageStudioPro:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Studio Pro")
        self.root.geometry("600x600")
        
        # Variables
        self.input_path = tk.StringVar()
        self.target_format = tk.StringVar(value="PNG")
        self.size_mode = tk.StringVar(value="Original Size")
        self.custom_w = tk.StringVar(value="1920")
        self.custom_h = tk.StringVar(value="1080")
        
        self.setup_ui()

    def setup_ui(self):
        # Header
        tk.Label(self.root, text="Image Converter & Resizer", font=("Arial", 18, "bold")).pack(pady=20)

        # 1. Selection
        tk.Button(self.root, text="Step 1: Select Image", command=self.load_file).pack()
        tk.Entry(self.root, textvariable=self.input_path, width=60).pack(pady=5)

        # 2. Format
        tk.Label(self.root, text="Step 2: Target Format", font=("Arial", 10, "bold")).pack(pady=10)
        formats = ["PNG", "JPEG", "WEBP", "ICO", "BMP", "TIFF"]
        self.fmt_menu = ttk.Combobox(self.root, textvariable=self.target_format, values=formats, state="readonly")
        self.fmt_menu.pack()
        self.fmt_menu.bind("<<ComboboxSelected>>", self.auto_size_suggestion)

        # 3. Sizing
        tk.Label(self.root, text="Step 3: Target Resolution", font=("Arial", 10, "bold")).pack(pady=10)
        sizes = ["Original Size", "Website (1920x1080)", "Mobile App (720x1280)", "App Icon (512x512)", "Custom Pixels"]
        self.size_menu = ttk.Combobox(self.root, textvariable=self.size_mode, values=sizes, state="readonly")
        self.size_menu.pack()
        self.size_menu.bind("<<ComboboxSelected>>", self.toggle_custom)

        # Custom Input (Hidden by default)
        self.custom_frame = tk.Frame(self.root)
        tk.Label(self.custom_frame, text="Width:").grid(row=0, column=0)
        tk.Entry(self.custom_frame, textvariable=self.custom_w, width=8).grid(row=0, column=1, padx=5)
        tk.Label(self.custom_frame, text="Height:").grid(row=0, column=2)
        tk.Entry(self.custom_frame, textvariable=self.custom_h, width=8).grid(row=0, column=3, padx=5)

        # 4. Action
        tk.Button(self.root, text="CONVERT & EXPORT", bg="#007BFF", fg="white", 
                  font=("Arial", 12, "bold"), command=self.process, height=2, width=25).pack(pady=30)

    def auto_size_suggestion(self, event):
        if self.target_format.get() == "ICO":
            self.size_mode.set("App Icon (512x512)")
        elif self.target_format.get() == "WEBP":
            self.size_mode.set("Website (1920x1080)")

    def toggle_custom(self, event):
        if self.size_mode.get() == "Custom Pixels":
            self.custom_frame.pack(pady=10)
        else:
            self.custom_frame.pack_forget()

    def load_file(self):
        path = filedialog.askopenfilename()
        if path: self.input_path.set(path)

    def process(self):
        if not self.input_path.get():
            return messagebox.showwarning("Error", "Select an image!")

        mode = self.size_mode.get()
        w, h = None, None

        if mode == "Website (1920x1080)": w, h = 1920, 1080
        elif mode == "App Icon (512x512)": w, h = 512, 512
        elif mode == "Mobile App (720x1280)": w, h = 720, 1280
        elif mode == "Custom Pixels":
            w, h = int(self.custom_w.get()), int(self.custom_h.get())

        save_path = filedialog.asksaveasfilename(defaultextension=f".{self.target_format.get().lower()}")
        if not save_path: return

        try:
            with Image.open(self.input_path.get()) as img:
                # Handle Transparency
                if self.target_format.get() in ["JPEG", "BMP"] and img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
                
                # Resize
                if w and h:
                    img = img.resize((w, h), Image.Resampling.LANCZOS)
                
                # Save
                img.save(save_path, quality=100, optimize=True)
            messagebox.showinfo("Success", "Saved Successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageStudioPro(root)
    root.mainloop()