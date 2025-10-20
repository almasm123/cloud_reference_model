import tkinter as tk
from tkinter import messagebox
import json
import os

# Load cloud layers info
with open(os.path.join("data", "layers.json")) as f:
    layers_info = json.load(f)

# Function to show info
def show_info(layer):
    info = layers_info.get(layer, None)
    if info:
        msg = f"Description: {info['description']}\n\nExamples: {', '.join(info['examples'])}\n\nSDG 9 Link: {info['sdg9_link']}"
        messagebox.showinfo(layer, msg)

# Create main window
root = tk.Tk()
root.title("Cloud Service Reference Model Explorer")
root.geometry("700x500")
root.configure(bg="#e0f7fa")

# Title
title = tk.Label(root, text="Cloud Service Reference Model Explorer", font=("Arial", 18, "bold"), bg="#e0f7fa")
title.pack(pady=10)

# Instruction
instr = tk.Label(root, text="Click a cloud layer or role to see details and SDG 9 link.", font=("Arial", 12), bg="#e0f7fa")
instr.pack(pady=5)

# Frame for buttons
frame = tk.Frame(root, bg="#e0f7fa")
frame.pack(pady=20)

# List of layers and roles
layers = ["IaaS", "PaaS", "SaaS", "Cloud Consumer", "Cloud Provider", "Cloud Broker", "Cloud Carrier", "Cloud Auditor"]

# Create buttons
for layer in layers:
    btn = tk.Button(frame, text=layer, width=20, height=2, bg="#80deea", fg="#000", font=("Arial", 10, "bold"),
                    command=lambda l=layer: show_info(l))
    btn.pack(pady=5)

# Optional: SDG 9 Info Button
def show_sdg9():
    msg = ("SDG 9: Industry, Innovation and Infrastructure\n\n"
           "Cloud computing helps achieve SDG 9 by providing:\n"
           "- Affordable and scalable infrastructure (IaaS)\n"
           "- Platforms for faster innovation (PaaS)\n"
           "- Ready-to-use software for industries and startups (SaaS)\n"
           "- Secure, reliable, and efficient digital infrastructure")
    messagebox.showinfo("SDG 9", msg)

sdg_btn = tk.Button(root, text="What is SDG 9?", width=25, height=2, bg="#4db6ac", fg="white", font=("Arial", 12, "bold"), command=show_sdg9)
sdg_btn.pack(pady=20)

# Run the GUI
root.mainloop()
