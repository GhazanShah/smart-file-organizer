import tkinter as tk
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

    preview_window = tk.Toplevel(window)

    preview_window.title("Preview")

    preview_window.geometry("600x400")

    text_box = tk.Text(preview_window)

    text_box.pack(fill="both", expand=True)

    for line in preview:
        text_box.insert("end", line + "\n")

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
