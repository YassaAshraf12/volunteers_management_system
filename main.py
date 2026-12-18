import customtkinter as ctk
import database.db_manager as db_manager
from gui.login_view import show_login_view
from gui.dashboard_view import show_dashboard_view
from database.db_manager import setup_database,cur
from database.seed_data import seed_all

# initializes database tables
def init_db():
    if hasattr(db_manager, "setup_database"):
        db_manager.setup_database()
    elif hasattr(db_manager, "init_db"):
        db_manager.init_db()


if db_manager.cur.execute("SELECT COUNT(*) FROM activities").fetchone()[0]==0:
    seed_all()

# opens the login screen inside the main window
def open_login():
    show_login_view(root, on_login_success=open_dashboard)


# opens the dashboard screen after successful login
def open_dashboard(user):
    show_dashboard_view(root, current_user=user, on_logout=open_login)


init_db()

ctk.set_appearance_mode("light")
root = ctk.CTk()
root.title("Volunteer Management System")
root.geometry("1100x680")

open_login()
root.mainloop()