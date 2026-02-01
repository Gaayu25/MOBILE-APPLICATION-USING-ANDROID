import tkinter as tk
from tkinter import font

# Create the main window
root = tk.Tk()
root.title("Greeting App")
root.geometry("400x250")
root.configure(bg="#f0f8ff")  # Light blue background

# Custom font
custom_font = font.Font(family="Helvetica", size=12, weight="bold")

# Label
label = tk.Label(root, text="Enter your name:", font=custom_font, bg="#f0f8ff", fg="#333")
label.pack(pady=10)

# Entry field
name_entry = tk.Entry(root, font=custom_font, width=30, bg="#ffffff", fg="#000000")
name_entry.pack(pady=5)

# Greeting label
greeting_label = tk.Label(root, text="", font=custom_font, bg="#f0f8ff", fg="#008080")
greeting_label.pack(pady=20)

# Button click event
def greet():
    name = name_entry.get()
    greeting_label.config(text=f"Hello, {name}! Welcome 😊")

# Button
greet_button = tk.Button(root, text="Greet Me", command=greet, font=custom_font, bg="#add8e6", fg="#000080")
greet_button.pack(pady=10)

# Run the application
root.mainloop()
