import tkinter as tk
from organizer import organize_downloads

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

window = tk.Tk()

window.title("Download Organizer")
window.geometry("400x200")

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
