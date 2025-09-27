#!/usr/bin/python
import customtkinter as ctk
import AppShow
import os
from time import sleep
import search
from settings import Settings
# ---------------------- Settings ----------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

background_color = "#292928"
searchbar_color = "#4D4D4D"

# ---------------------- Window ----------------------
fruity = ctk.CTk()
fruity.title("Fruity")
fruity.geometry("600x70")
fruity.overrideredirect(True)  # Do not show the window in the taskbar

# Center the window
screen_width = fruity.winfo_screenwidth()
screen_height = fruity.winfo_screenheight()
x = int((screen_width - 600) / 2)
y = int((screen_height - 70) / 2)
fruity.geometry(f"600x70+{x}+{y}")
fruity.configure(bg=background_color)

# ---------------------- Search Bar ----------------------
search_bar = ctk.CTkEntry(
    fruity,
    placeholder_text="Search...",
    width=500,
    height=40,
    fg_color=searchbar_color,
    bg_color=background_color,
    border_width=0,
)
search_bar.pack(fill="both", expand=True, padx=10, pady=10)
search_bar.focus()  # Initial focus

# ---------------------- Result Frame ----------------------
result_frame = ctk.CTkScrollableFrame(fruity, width=580, height=0)
result_frame.pack(padx=10, pady=(0,10))

# ---------------------- Settings Button Etc ----------------------
settings_btn = ctk.CTkButton(fruity, text="Settings", command=Settings, fg_color=background_color, corner_radius=5, bg_color=background_color)
settings_btn.pack(side="right", padx=10, pady=10)

# ---------------------- Functions ----------------------
def update_results(event=None):
    query = search_bar.get().strip()
    results = AppShow.searchApp(query) if query else []

    # Clear previous results
    for widget in result_frame.winfo_children():
        widget.destroy()

    if results:
        # Add new results
        for app in results:
            label = ctk.CTkLabel(result_frame, text=app, fg_color="#3A3A3A", corner_radius=5)
            label.pack(fill="x", pady=2)
            label.bind("<Button-1>", lambda e, app=app: open_app(app))
        # Adjust window height
        new_height = 70 + min(len(results)*30, 300)
    else:
        new_height = 70  # Only show the search bar height

    fruity.geometry(f"600x{new_height}+{x}+{y}")

def open_app(app_name):
    """Open the selected app and close the window"""
    for path in [
        os.path.expandvars(r'%APPDATA%\Microsoft\Windows\Start Menu\Programs'),
        os.path.expandvars(r'%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs')
    ]:
        for root, dirs, files in os.walk(path):
            for file in files:
                if file.endswith(".lnk") and file.replace(".lnk","") == app_name:
                    filepath = os.path.join(root, file)
                    os.startfile(filepath)  # Safe way to open a file on Windows
                    fruity.destroy()
                    return

def on_enter(event):
    """Open the first result when Enter is pressed"""
    results = AppShow.searchApp(search_bar.get().strip())
    if results:
        open_app(results[0])
        sleep(0.5)
        print("[+] Mission done exitting...")
        fruity.destroy()
    else:
        print("[!] App not found searching on google...")
        search.search(search_bar.get().strip())
        sleep(0.5)
        print("[+] Mission done exitting...")
        fruity.destroy()

def close_app(event=None):
    """Close the window when ESC is pressed"""
    fruity.destroy()

def open_settings(event=None):
    Settings()
# ---------------------- Bindings ----------------------
search_bar.bind("<KeyRelease>", update_results)  # Filter results when typing
search_bar.bind("<Return>", on_enter)            # Open the first result when Enter is pressed
fruity.bind("<Escape>", close_app) 
             # Close the window when ESC is pressed

# ---------------------- Start ----------------------

fruity.mainloop()

