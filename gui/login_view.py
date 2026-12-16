import customtkinter as ctk
from models.auth_model import login_user


#displays the login screen inside the main window
def show_login_view(root, on_login_success):
    # clear any previous widgets from the window
    for widget in root.winfo_children():
        widget.destroy()

    #main frame
    bg = ctk.CTkFrame(root, fg_color="#F7FBFA")
    bg.pack(fill="both", expand=True)

    #login card
    card = ctk.CTkFrame(
        bg,
        width=380,
        corner_radius=16,
        fg_color="#E9F4F0",
        border_width=2,
        border_color="#D4EFE6",
    )
    card.place(relx=0.5, rely=0.5, anchor="center")

    #app title and subtitle
    ctk.CTkLabel(
        card,
        text="VolunteerHub",
        font=("Segoe UI", 24, "bold"),
        text_color="#162E46",
    ).pack(pady=(30, 4), padx=40)

    ctk.CTkLabel(
        card,
        text="Welcome back! Login to continue",
        font=("Segoe UI", 13),
        text_color="#287D68",
    ).pack(pady=(0, 22))

    #username input
    username_entry = ctk.CTkEntry(
        card,
        width=300,
        height=40,
        placeholder_text="Username",
        fg_color="#F7FbFA",
        border_color="#9BD8C6",
        text_color="#162E46",
    )
    username_entry.pack(pady=(0, 12), padx=25)

    #password input
    password_entry = ctk.CTkEntry(
        card,
        width=300,
        height=40,
        placeholder_text="Password",
        show="*",
        fg_color="#F7FBFA",
        border_color="#9BD8C6",
        text_color="#162E46",
    )
    password_entry.pack(pady=(0, 8), padx=35)

    #error message
    error_label = ctk.CTkLabel(
        card,
        text="",
        font=("Segoe UI", 12, "bold"),
        text_color="#C0392B",
    )
    error_label.pack(pady=(0, 8))

    # checks login and moves to the dashboard if valid
    def handle_login():
        user = login_user(username_entry.get(), password_entry.get())
        if not user:
            error_label.configure(text="Invalid username or password")
            return
        on_login_success(user)

    #login button
    ctk.CTkButton(
        card,
        text="Login",
        width=300,
        height=40,
        corner_radius=10,
        fg_color="#287D68",
        hover_color="#162E46",
        text_color="#F7FBFA",
        font=("Segoe UI", 14, "bold"),
        command=handle_login,
    ).pack(pady=(0, 30), padx=35)

    #helper note
    ctk.CTkLabel(
        card,
        text="Need an account? Contact your team admin.",
        font=("Segoe UI", 11),
        text_color="#287D68",
    ).pack(pady=(0, 20), padx=35)


#for testing
if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    app = ctk.CTk()
    app.geometry("900x600")
    show_login_view(app, lambda user: print("Success:", user))
    app.mainloop()