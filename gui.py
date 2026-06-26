import json
import tkinter as tk
from tkinter import filedialog
from pathlib import Path
import random
from organizer import (
    organize_downloads,
    preview_downloads,
    load_custom_rules
)



def run_organizer():

    status_label.config(text="Status: Organizing...")

    window.update()

    try:
        
        folder = selected_folder or (Path.home() / "Downloads")
        
        moved_files = organize_downloads(folder)

        status_label.config(
            text=f"Status: Complete! Moved {moved_files} files"
        )
    
    except Exception as error:
        status_label.config(text=f"Error: {error}")




def save_category(category_name):

    with open("settings.json", "r") as file:

        settings = json.load(file)

    if category_name not in settings["custom_categories"]:

        settings["custom_categories"][category_name] = []

    with open("settings.json", "w") as file:

        json.dump(
            settings,
            file,
            indent=4
        )
   
   
        
def update_categories_label():

    categories = load_categories()

    text = "Custom Categories:\n"

    if categories:

        text += "\n".join(categories)

    else:

        text += "None"

    categories_label.config(text=text)


        
def load_categories():

    with open("settings.json", "r") as file:

        settings = json.load(file)

    return settings["rules"]



def get_category_list():
    with open("settings.json", "r") as file:
        settings = json.load(file)
    return list(settings["rules"].keys())



def open_settings():

    settings_window = tk.Toplevel(window)

    settings_window.title("Settings")

    settings_window.geometry("500x500")

    text_box = tk.Text(
         settings_window,
         height=8
    )

    text_box.pack(fill="both")
    
    def refresh_rules():

        text_box.config(state="normal")

        text_box.delete("1.0", "end")

        rules = load_custom_rules()

        for category, extensions in rules.items():

            line = (
                f"{category} -> "
                f"{', '.join(extensions)}\n"
            )

            text_box.insert("end", line)

        text_box.config(state="disabled")
    
    
    
    category_frame = tk.Frame(settings_window)
    category_frame.pack(pady=5)

    tk.Label(category_frame, text="Category:").pack(side="left")

    category_var = tk.StringVar()

    category_dropdown = tk.OptionMenu(
        category_frame,
        category_var,
        *get_category_list()
    )

    category_dropdown.pack(side="left")
    


    def add_category():

        category = category_var.get()

        if not category:
            return

        save_category(category)

        status_label.config(
            text=f"Created: {category}"
        )

        refresh_rules()

        category_var.set("")


    def delete_category():

        category = category_var.get()

        if not category:
            return

        with open("settings.json", "r") as file:

            settings = json.load(file)

        if category in settings["custom_categories"]:

            del settings["custom_categories"][category]

        with open("settings.json", "w") as file:

            json.dump(
                settings,
                file,
                indent=4
            )

        status_label.config(
            text=f"Deleted {category}"
        )

        refresh_rules()

        category_var.set("")


#    add_category_button = tk.Button(
#        settings_window,
#        text="Add Category",
#        command=add_category
#    )

#    add_category_button.pack(pady=10)
    
    
#    delete_category_button = tk.Button(
#        settings_window,
#        text="Delete Category",
#        command=delete_category
#    )

#    delete_category_button.pack(pady=5)



    def add_extension():

        category = category_var.get()

        extension = extension_entry.get()
        
        if not category or not extension:
            return

        with open("settings.json", "r") as file:

            settings = json.load(file)

        if category in settings["custom_categories"]:

            if extension not in settings["custom_categories"][category]:

                settings["custom_categories"][category].append(
                    extension
                )

        with open("settings.json", "w") as file:

            json.dump(
                settings,
                file,
                indent=4
            )

        status_label.config(
            text=f"Added {extension} to {category}"
        )
        
        refresh_rules()
        
        category_entry.delete(0, "end")
        extension_entry.set("")
    
    
    def remove_extension():

        category = category_var.get()

        extension = extension_entry.get()
        
        if not category or not extension:
            return

        with open("settings.json", "r") as file:

            settings = json.load(file)

        if category in settings["custom_categories"]:

            if extension in settings["custom_categories"][category]:

                settings["custom_categories"][category].remove(
                    extension
                )

        with open("settings.json", "w") as file:

            json.dump(
                settings,
                file,
                indent=4
            )

        status_label.config(
            text=f"Removed {extension} from {category}"
        )
        
        refresh_rules()
        
        category_entry.delete(0, "end")
        extension_entry.set("")

#    add_button = tk.Button(
#        settings_window,
#        text="Add Extension",
#        command=add_extension
#    )
    
#    add_button.pack(pady=5)
    
#    remove_button = tk.Button(
#        settings_window,
#        text="Remove Extension",
#        command=remove_extension
#    )

#    remove_button.pack(pady=5)

    refresh_rules()

        
def run_preview():
    
    folder = selected_folder or (Path.home() / "Downloads")

    preview = preview_downloads(folder)
    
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


def select_folder():

    global selected_folder

    selected_folder = filedialog.askdirectory()

    if selected_folder:

        folder_label.config(
            text=selected_folder
        )


window = tk.Tk()

window.title("Smart File Organizer")
window.geometry("700x500")

selected_folder = None


title_label = tk.Label(
    window,
    text="Smart File Organizer",
    font=("Arial", 18, "bold")
)

title_label.pack(pady=10)


folder_frame = tk.LabelFrame(
    window,
    text="Source Folder"
)

folder_frame.pack(
    fill="x",
    padx=10,
    pady=5
)


folder_button = tk.Button(
    folder_frame,
    text="Browse",
    command=select_folder
)

folder_button.pack(
    side="left",
    padx=10,
    pady=10
)


folder_label = tk.Label(
    folder_frame,
    text="No folder selected"
)

folder_label.pack(
    side="left",
    padx=10
)


actions_frame = tk.LabelFrame(
    window,
    text="Actions"
)

actions_frame.pack(
    fill="x",
    padx=10,
    pady=5
)


preview_button = tk.Button(
    actions_frame,
    text="Preview",
    command=run_preview
)

preview_button.pack(
    side="left",
    padx=10,
    pady=10
)


organize_button = tk.Button(
    actions_frame,
    text="Organize",
    command=run_organizer
)

organize_button.pack(
    side="left",
    padx=10
)


settings_button = tk.Button(
    actions_frame,
    text="Settings",
    command=open_settings
)

settings_button.pack(
    side="left",
    padx=10
)


preview_frame = tk.LabelFrame(
    window,
    text="Preview Results"
)

preview_frame.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)


preview_label = tk.Label(
    preview_frame,
    text="Preview results will appear here"
)

preview_label.pack(
    pady=20
)


status_frame = tk.LabelFrame(
    window,
    text="Status"
)

status_frame.pack(
    fill="x",
    padx=10,
    pady=5
)


status_label = tk.Label(
    status_frame,
    text="Ready"
)

status_label.pack(
    pady=5
)


window.mainloop()
