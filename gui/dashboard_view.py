import customtkinter as ctk
from gui.participation_view import admin_participation_page, volunteer_participation_page

# builds and displays the main dashboard based on user role
def show_dashboard_view(root, current_user, on_logout):
    # clear any previous widgets from the window
    for widget in root.winfo_children():
        widget.destroy()

    role = current_user.get("role", "volunteer")
    name = current_user.get("full_name") or current_user.get("username", "User")

    # main background frame
    bg = ctk.CTkFrame(root, fg_color="#F7FBFA", corner_radius=0)
    bg.pack(fill="both", expand=True)

    # top navigation bar
    top_bar = ctk.CTkFrame(bg, fg_color="#162E46", corner_radius=0)
    top_bar.pack(fill="x")

    ctk.CTkLabel(
        top_bar,
        text="VolunteerHub",
        font=("Segoe UI", 20, "bold"),
        text_color="#F7FBFA",
    ).pack(side="left", padx=24, pady=14)

    # logout button
    ctk.CTkButton(
        top_bar,
        text="Log out",
        width=90,
        height=34,
        corner_radius=8,
        fg_color="#287D68",
        hover_color="#9BD8C6",
        text_color="#F7FBFA",
        font=("Segoe UI", 12, "bold"),
        command=on_logout,
    ).pack(side="right", padx=(10, 24), pady=14)

    # current user name and role
    ctk.CTkLabel(
        top_bar,
        text=f"{name} ({role.capitalize()})",
        font=("Segoe UI", 13, "bold"),
        text_color="#9BD8C6",
    ).pack(side="right", padx=10, pady=14)

    #tabs bar 
    tabs_bar = ctk.CTkFrame(bg, fg_color="#E9F4F0", corner_radius=0)
    tabs_bar.pack(fill="x")

    #divider under tabs
    ctk.CTkFrame(bg, height=2, fg_color="#D4EFE6", corner_radius=0).pack(fill="x")

    #main content area 
    content_frame = ctk.CTkFrame(bg, fg_color="transparent")
    content_frame.pack(fill="both", expand=True, padx=24, pady=20)

    #select tabs list according to user role
    if role == "admin":
        tabs = [
            ("Volunteers", volunteers_page),
            ("Activities", activities_page),
            ("Participation", admin_participation_page),
            ("Reports", reports_page),
        ]
    else:
        tabs = [
            ("Available Activities", available_activities_page),
            ("My Participations", volunteer_participation_page),
        ]

    tab_buttons = []

    #highlights the clicked tab and loads its page
    def open_tab(selected_btn, page_func):
        for btn in tab_buttons:
            btn.configure(fg_color="transparent", text_color="#162E46")
        selected_btn.configure(fg_color="#287D68", text_color="#F7FBFA")

        for widget in content_frame.winfo_children():
            widget.destroy()

        # Send current_user only for my_participations_page.
        if page_func == volunteer_participation_page:
            page_func(content_frame, current_user)
        else:
            page_func(content_frame)

    # create a button for each tab
    for index, (title, page_func) in enumerate(tabs):
        btn = ctk.CTkButton(
            tabs_bar,
            text=title,
            height=34,
            corner_radius=8,
            fg_color="transparent",
            hover_color="#D4EFE6",
            text_color="#162E46",
            font=("Segoe UI", 13, "bold"),
        )
        btn.configure(command=lambda b=btn, f=page_func: open_tab(b, f))
        btn.pack(side="left", padx=(24 if index == 0 else 8, 0), pady=9)
        tab_buttons.append(btn)

    # open the first tab by default
    open_tab(tab_buttons[0], tabs[0][1])






#simple placeholder card until each member connects their view
def show_placeholder(parent, title):
    card = ctk.CTkFrame(
        parent,
        corner_radius=16,
        fg_color="#E9F4F0",
        border_width=2,
        border_color="#D4EFE6",
    )
    card.pack(fill="both", expand=True, padx=10, pady=10)

    ctk.CTkLabel(
        card,
        text=title,
        font=("Segoe UI", 22, "bold"),
        text_color="#162E46",
    ).pack(pady=(90, 8))

    ctk.CTkLabel(
        card,
        text="Waiting for team implementation",
        font=("Segoe UI", 14),
        text_color="#287D68",
    ).pack()


# temporary placeholder pages
def volunteers_page(parent):
    show_placeholder(parent, "Yousef")


def activities_page(parent):
    show_placeholder(parent, "Yoanna")



def reports_page(parent):
    show_placeholder(parent, "Hana")


def available_activities_page(parent):
    show_placeholder(parent, "Yoanna")


