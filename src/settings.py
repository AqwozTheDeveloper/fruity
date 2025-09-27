def Settings():
    import customtkinter as ctk
    import webbrowser
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")

    background_color = "#292928"
    second_color = "#262626"
    app = ctk.CTk()

    app.title("Fruity Settings")
    app.configure(bg=background_color)

    window_width = 1300
    window_height = 600
    x_cordinate = int((app.winfo_screenwidth() / 2) - (window_width / 2))
    y_cordinate = int((app.winfo_screenheight() / 2) - (window_height / 2))
    app.geometry(f"{window_width}x{window_height}+{x_cordinate}+{y_cordinate}")

    github_url = "https://github.com/AqwozTheDeveloper/fruity"

    def plugins_btn_click():
        print("Plugins button clicked")

    def github_direct():
        print("Github button clicked")
        webbrowser.open_new_tab(github_url)


    installed_plugins = []

    settings_section_left_bar = ctk.CTkFrame(app, fg_color=second_color)
    settings_section_left_bar.pack(side="left", fill="both")

    plugins_btn = ctk.CTkButton(
        settings_section_left_bar,
        text="Plugins",
        width=200,
        height=30,
        fg_color="#5E5E5E",
        hover_color="#D5D5D5",
        command=plugins_btn_click
    )
    plugins_btn.pack(pady=2)

    github_btn = ctk.CTkButton(
        settings_section_left_bar,
        text="Github",
        width=200,
        height=30,
        fg_color="#5E5E5E",
        hover_color="#D5D5D5",
        command=github_direct
    )
    github_btn.pack(pady=2)


    app.mainloop()

