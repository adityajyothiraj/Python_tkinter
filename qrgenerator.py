import tkinter as tk
from tkinter import messagebox
import qrcode
from PIL import Image, ImageTk

def generate_qr():
    data = entry.get().strip()

    if not data:
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    img.save("generated_qr.png")

    img = img.resize((250, 250))
    photo = ImageTk.PhotoImage(img)

    qr_label.config(image=photo)
    qr_label.image = photo

    status_label.config(
        text="QR Code saved as generated_qr.png"
    )

# Main Window
root = tk.Tk()
root.title("QR Code Generator")
root.geometry("400x450")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="QR Code Generator",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# Input Label
input_label = tk.Label(
    root,
    text="Enter Text or URL:"
)
input_label.pack()

# Text Entry
entry = tk.Entry(
    root,
    width=40,
    font=("Arial", 12)
)
entry.pack(pady=10)

# Generate Button
generate_btn = tk.Button(
    root,
    text="Generate QR Code",
    command=generate_qr,
    font=("Arial", 12)
)
generate_btn.pack(pady=10)

# QR Display
qr_label = tk.Label(root)
qr_label.pack(pady=10)

# Status Label
status_label = tk.Label(
    root,
    text="",
    fg="green"
)
status_label.pack()

# Run App
root.mainloop()