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



def load_settings():
    with open("settings.json", "r") as f:
        return json.load(f)


def save_settings(settings):
    with open("settings.json", "w") as f:
        json.dump(settings, f, indent=4)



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



def get_rule_list():

    with open("settings.json", "r") as file:

        settings = json.load(file)

    return list(
        settings["rules"].keys()
    )



def open_settings():

    settings_window = tk.Toplevel(window)
    
    canvas = tk.Canvas(settings_window)
    scrollbar = tk.Scrollbar(settings_window, orient="vertical", command=canvas.yview)
    
    settings = load_settings()

    settings_window.title("Settings")
    settings_window.geometry("800x700")

    title_label = tk.Label(
        settings_window,
        text="Rule Manager",
        font=("Arial", 14, "bold")
    )

    title_label.pack(pady=10)

    rule_frame = tk.Frame(settings_window)
    rule_frame.pack(pady=5)

    tk.Label(
        rule_frame,
        text="Rule:"
    ).pack(side="left")

    rule_var = tk.StringVar()

    rule_dropdown = tk.OptionMenu(
        rule_frame,
        rule_var,
        *settings["rules"].keys()
    )

    rule_dropdown.pack(side="left")

    rule_info = tk.Label(
        settings_window,
        justify="left",
        anchor="w"
    )

    rule_info.pack(
        fill="x",
        padx=10,
        pady=10
    )

    ext_listbox = tk.Listbox(settings_window)
    ext_listbox.pack(fill="both", expand=True, padx=10, pady=10)
    
    

    rules_list = tk.Text(
        settings_window,
        height=10
    )

    rules_list.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    rules_list.config(state="normal")

    with open("settings.json", "r") as file:

        settings = json.load(file)

    for rule_name in settings["rules"]:

        rules_list.insert(
            "end",
            f"{rule_name}\n"
        )

    rules_list.config(state="disabled")

    def refresh_rule_info():

        rule = rule_var.get()

        if not rule:
            return

        settings = load_settings()

        extensions = settings["rules"][rule]["extensions"]

        destination = settings["rules"][rule]["destination"]

        rule_info.config(
            text=
            f"Extensions:\n"
            f"{', '.join(extensions)}\n\n"
            f"Destination:\n"
            f"{destination or 'Default Folder'}"
        )
        
        ext_listbox.delete(0, tk.END)

        for ext in extensions:
            ext_listbox.insert(tk.END, ext)
            
            
    def add_extension():
        rule = rule_var.get()
        if not rule:
            return

        new_ext = tk.simpledialog.askstring(
            "Add Extension",
            "Enter extension like .pdf"
        )

        if not new_ext:
            return

        settings = load_settings()

        if new_ext not in settings["rules"][rule]["extensions"]:
            settings["rules"][rule]["extensions"].append(new_ext)

            save_settings(settings)

            refresh_rule_info()
            
        
    
    def change_destination():

        rule = rule_var.get()

        if not rule:
            return

        destination = filedialog.askdirectory()

        if not destination:
            return

        with open("settings.json", "r") as file:

            settings = json.load(file)

        settings["rules"][rule]["destination"] = destination

        with open("settings.json", "w") as file:

            json.dump(
                settings,
                file,
                indent=4
            )

        refresh_rule_info()
        

        
    destination_button = tk.Button(
        settings_window,
        text="Change Destination",
        command=change_destination
    )

    destination_button.pack(pady=5)
    
    
    add_ext_button = tk.Button(
        settings_window,
        text="Add Extension",
        command=lambda: add_extension()
    )
    add_ext_button.pack(pady=5)      
        
        

    rule_var.trace_add(
        "write",
        lambda *args: refresh_rule_info()
    )

    rules = get_rule_list()

    if rules:

        rule_var.set(rules[0])


        

def run_preview():

    folder = selected_folder or (Path.home() / "Downloads")

    preview = preview_downloads(folder)

    preview_text.config(state="normal")

    preview_text.delete("1.0", "end")

    counts = {}

    for _, category in preview:

        counts[category] = counts.get(category, 0) + 1

    for category, count in sorted(counts.items()):

        preview_text.insert(
            "end",
            f"{count} files will be moved to {category}\n"
        )

    preview_text.config(state="disabled")

    status_label.config(
        text=f"Preview complete: {len(preview)} files"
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
window.geometry("700x600")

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


preview_text = tk.Text(
    preview_frame,
    height=10
)

preview_text.pack(
    fill="both",
    expand=True,
    padx=5,
    pady=5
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
