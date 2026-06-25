import tkinter as tk
import random
from organizer import organize_downloads, preview_downloads

def run_organizer():

    status_label.config(text="Status: Organizing...")

    window.update()

    try:
        moved_files = organize_downloads()

        status_label.config(
            text=f"Status: Complete! Moved {moved_files} files"
        )
    
    except Exception as error:
        status_label.config(text=f"Error: {error}")
        
def run_preview():

    preview = preview_downloads()
    
    colors = [
        "red",
        "blue",
        "green",
        "purple",
        "orange",
        "brown",
        "cyan",
        "magenta"
    ]
    
    category_colors = {}

    for _, category in preview:

        if category not in category_colors:
            category_colors[category] = random.choice(colors)
    
    preview_window = tk.Toplevel(window)

    preview_window.title("Preview")

    preview_window.geometry("600x400")

    scrollbar = tk.Scrollbar(preview_window)

    scrollbar.pack(side="right", fill="y")

    text_box = tk.Text(
        preview_window,
        yscrollcommand=scrollbar.set
    )

    text_box.pack(fill="both", expand=True)

    scrollbar.config(command=text_box.yview)
    
    for category, color in category_colors.items():

        text_box.tag_config(
            category,
            foreground=color
        )

    for filename, category in preview:

        text_box.insert("end", filename)

        text_box.insert("end", " -> ")

        text_box.insert(
            "end",
            category,
            category
        )

        text_box.insert("end", "\n")
        
    text_box.config(state="disabled")
        
    status_label.config(
        text=f"Preview: {len(preview)} files found"
    )

window = tk.Tk()

window.title("Download Organizer")
window.geometry("400x200")


preview_button = tk.Button(
    window,
    text="Preview",
    command=run_preview
)

preview_button.pack(pady=10)

button = tk.Button(
    window,
    text="Organize Downloads",
    command=run_organizer
)

button.pack(pady=40)

status_label = tk.Label(
    window,
    text="Status: Ready"
)

status_label.pack()

window.mainloop()
