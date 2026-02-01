import tkinter as tk
from tkinter import ttk

# --- Main Window Setup ---
root = tk.Tk()
root.title("GREETING APP")
root.geometry("550x400")
root.config(bg="#F9FBFD")

# --- Fonts and Colors ---
title_font = ("Helvetica", 18, "bold")
label_font = ("Arial", 12)
button_font = ("Verdana", 10, "bold")

# --- Default State Variables ---
font_size_var = tk.IntVar(value=14)
color_var = tk.StringVar(value="Default")
font_style_var = tk.StringVar(value="Comic Sans MS")
dark_mode_var = tk.BooleanVar(value=False)

# --- Available Options ---
font_styles = ["Arial", "Comic Sans MS", "Times New Roman", "Courier New", "Verdana"]
font_sizes = [10, 12, 14, 16, 18, 20, 22]
colors = {
    "Light Blue": "#E0F7FA",
    "Light Pink": "#F8BBD0",
    "Mint Green": "#C8E6C9",
    "Light Yellow": "#FFF9C4",
    "Default": "#F9FBFD"
}

# --- UI Components ---
title_label = tk.Label(root, text="🌟 Smart Greeting App 🌟", font=title_font, fg="#1B4965", bg="#F9FBFD")
title_label.pack(pady=10)

name_label = tk.Label(root, text="Enter your name:", font=label_font, bg="#F9FBFD")
name_label.pack(pady=5)
name_entry = tk.Entry(root, width=30, font=("Arial", 12))
name_entry.pack(pady=5)

# --- Font Size Selector ---
font_size_label = tk.Label(root, text="Select Font Size:", font=label_font, bg="#F9FBFD")
font_size_label.pack(pady=5)
font_dropdown = ttk.Combobox(root, textvariable=font_size_var, values=font_sizes, width=5, state="readonly")
font_dropdown.pack(pady=5)

# --- Font Style Selector ---
font_style_label = tk.Label(root, text="Select Font Style:", font=label_font, bg="#F9FBFD")
font_style_label.pack(pady=5)
font_style_dropdown = ttk.Combobox(root, textvariable=font_style_var, values=font_styles, width=20, state="readonly")
font_style_dropdown.pack(pady=5)

# --- Background Color Selector ---
bg_label = tk.Label(root, text="Choose Background Color:", font=label_font, bg="#F9FBFD")
bg_label.pack(pady=5)
color_dropdown = ttk.Combobox(root, textvariable=color_var, values=list(colors.keys()), state="readonly", width=15)
color_dropdown.pack(pady=5)

# --- Dark Mode Toggle ---
dark_mode_check = tk.Checkbutton(root, text="🌙 Enable Dark Mode", variable=dark_mode_var, bg="#F9FBFD", font=label_font)
dark_mode_check.pack(pady=10)

# --- Output Label ---
output_label = tk.Label(root, text="", font=("Comic Sans MS", 14, "bold"), bg="#F9FBFD")
output_label.pack(pady=20)

# --- Functionality ---
def apply_theme(bg_color, fg_color):
    """Apply background and text colors to all widgets."""
    widgets = [root, title_label, name_label, font_size_label, font_style_label, bg_label, dark_mode_check, output_label]
    for w in widgets:
        w.config(bg=bg_color, fg=fg_color)
    root.config(bg=bg_color)

def greet_user():
    name = name_entry.get().strip()
    selected_size = font_size_var.get()
    selected_font = font_style_var.get()
    selected_color = colors[color_var.get()]
    dark_mode = dark_mode_var.get()

    # Dark mode overrides background
    if dark_mode:
        bg_color = "#2C2C2C"
        fg_color = "#F5F5F5"
        greet_color = "#7CFC00"
    else:
        bg_color = selected_color
        fg_color = "#1B4965"
        greet_color = "#2E8B57"

    apply_theme(bg_color, fg_color)

    if not name:
        output_label.config(text="⚠️ Please enter your name!", fg="red", bg=bg_color)
    else:
        output_label.config(
            text=f"Hello, {name}! 👋",
            font=(selected_font, selected_size, "bold"),
            fg=greet_color,
            bg=bg_color
        )

# --- Greet Button ---
greet_button = tk.Button(root, text="✨ Greet Me ✨", font=button_font, fg="white", bg="#1B4965",
                         width=15, command=greet_user)
greet_button.pack(pady=10)

# --- Run Application ---
root.mainloop()
