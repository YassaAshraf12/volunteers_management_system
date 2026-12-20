
import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import datetime
import sqlite3
from models.activity_model import (
    add_activity, update_activity, delete_activity,
    get_all_activities_with_counts, get_upcoming_activities
)

BTN = "#287D68"
BTN_HOVER = "#162E46"
TITLE = "#162E46"
CARD = "#E9F4F0"
BORDER = "#D4EFE6"
BG = "#F7FBFA"
MINT = "#9BD8C6"
RED = "#C0392B"
FONT = "Segoe UI"
STATUSES = ["Upcoming", "Completed", "Cancelled"]


# builds one small statistic card and returns its number label
def stat_card(parent, column, label, bg, number_color, label_color, border=0):
    card = ctk.CTkFrame(parent, fg_color=bg, corner_radius=14,
                        border_width=border, border_color=BORDER)
    card.grid(row=0, column=column, sticky="ew", padx=(0 if column == 0 else 8, 0))
    number = ctk.CTkLabel(card, text="0", font=(FONT, 30, "bold"), text_color=number_color)
    number.pack(anchor="w", padx=18, pady=(12, 0))
    ctk.CTkLabel(card, text=label, font=(FONT, 13), text_color=label_color).pack(
        anchor="w", padx=18, pady=(0, 12))
    return number


# builds a label with an entry under it and returns the entry
def labeled_entry(parent, label, placeholder=""):
    ctk.CTkLabel(parent, text=label, font=(FONT, 12, "bold"), text_color=BTN,
                 anchor="w").pack(fill="x", padx=20, pady=(10, 2))
    entry = ctk.CTkEntry(parent, height=36, placeholder_text=placeholder,
                         fg_color=BG, border_color=MINT, text_color=TITLE)
    entry.pack(fill="x", padx=20)
    return entry


# admin tab: activities table on the left, add/edit form on the right
def activities_page(parent):
    state = {"id": None}   # id of the activity selected in the table

    page = ctk.CTkFrame(parent, fg_color="transparent")
    page.pack(fill="both", expand=True)
    page.grid_columnconfigure(0, weight=1)
    page.grid_rowconfigure(0, weight=1)

    left = ctk.CTkFrame(page, fg_color="transparent")
    left.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
    right = ctk.CTkFrame(page, width=290, fg_color=CARD, corner_radius=16,
                         border_width=2, border_color=BORDER)
    right.grid(row=0, column=1, sticky="n")

    # ---------- left side: header, stats, search, table ----------
    ctk.CTkLabel(left, text="Activities", font=(FONT, 28, "bold"),
                 text_color=TITLE).pack(anchor="w")
    ctk.CTkLabel(left, text="Manage what volunteers can sign up for.",
                 font=(FONT, 14), text_color=BTN).pack(anchor="w", pady=(0, 12))

    stats = ctk.CTkFrame(left, fg_color="transparent")
    stats.pack(fill="x")
    stats.grid_columnconfigure((0, 1, 2), weight=1, uniform="stat")
    total_lbl = stat_card(stats, 0, "Activities", CARD, TITLE, TITLE, border=2)
    upcoming_lbl = stat_card(stats, 1, "Upcoming", BTN, "#F7FBFA", "#F7FBFA")
    pending_lbl = stat_card(stats, 2, "Pending requests", TITLE, MINT, "#F7FBFA")

    search_var = ctk.StringVar()
    ctk.CTkEntry(left, textvariable=search_var, height=40,
                 placeholder_text="Search title or location",
                 fg_color=BG, border_color=MINT, text_color=TITLE).pack(fill="x", pady=12)

    ctk.CTkButton(left, text="Refresh activities", height=32, fg_color=BTN,
                  hover_color=BTN_HOVER, text_color=BG,
                  command=lambda: refresh()).pack(anchor="e", pady=(0, 8))

    table_card = ctk.CTkFrame(left, fg_color=CARD, corner_radius=14,
                              border_width=2, border_color=BORDER)
    table_card.pack(fill="both", expand=True)

    # own style names, so other tabs' tables are not affected
    style = ttk.Style()
    style.theme_use("default")
    style.configure("Act.Treeview", background="#FFFFFF", fieldbackground="#FFFFFF",
                    foreground=TITLE, rowheight=34, borderwidth=0, font=(FONT, 11))
    style.configure("Act.Treeview.Heading", background=TITLE, foreground="white",
                    font=(FONT, 11, "bold"), relief="flat", padding=(8, 8))
    style.map("Act.Treeview", background=[("selected", MINT)],
              foreground=[("selected", TITLE)])
    style.map("Act.Treeview.Heading", background=[("active", BTN)])

    columns = ("id", "title", "location", "date", "hours", "status", "reg")
    heads = ("ID", "Title", "Location", "Date", "Hrs", "Status", "Appr / Pend")
    widths = (48, 150, 100, 100, 50, 90, 90)
    tree = ttk.Treeview(table_card, columns=columns, show="headings",
                        style="Act.Treeview", selectmode="browse")
    for col, head, width in zip(columns, heads, widths):
        tree.heading(col, text=head, anchor="w")
        tree.column(col, width=width, anchor="w", stretch=(col == "title"))
    tree.tag_configure("Completed", foreground=BTN)
    tree.tag_configure("Cancelled", foreground=RED)
    tree.pack(fill="both", expand=True, padx=8, pady=8)

    # ---------- right side: form ----------
    ctk.CTkLabel(right, text="Add / Edit activity", font=(FONT, 18, "bold"),
                 text_color=TITLE).pack(anchor="w", padx=20, pady=(18, 0))
    title_entry = labeled_entry(right, "Title")
    location_entry = labeled_entry(right, "Location")
    date_entry = labeled_entry(right, "Date (YYYY-MM-DD)", "2026-12-31")
    hours_entry = labeled_entry(right, "Credit hours")

    ctk.CTkLabel(right, text="Status", font=(FONT, 12, "bold"), text_color=BTN,
                 anchor="w").pack(fill="x", padx=20, pady=(10, 2))
    status_box = ctk.CTkComboBox(right, values=STATUSES, state="readonly", height=36,
                                 fg_color=BG, border_color=MINT, button_color=BTN,
                                 button_hover_color=BTN_HOVER, text_color=TITLE,
                                 dropdown_fg_color=BG, dropdown_text_color=TITLE)
    status_box.set("Upcoming")
    status_box.pack(fill="x", padx=20)

    message = ctk.CTkLabel(right, text="", font=(FONT, 12, "bold"), wraplength=240)
    message.pack(pady=(10, 0), padx=20)

    # shows a green (ok) or red (error) message under the form
    def show_message(text, ok=True):
        message.configure(text=text, text_color=BTN if ok else RED)

    # fills the form fields with the given values
    def set_fields(title, location, date, hours, status):
        for entry, value in ((title_entry, title), (location_entry, location),
                             (date_entry, date), (hours_entry, hours)):
            entry.delete(0, "end")
            entry.insert(0, value)
        status_box.set(status)

    # empties the form and forgets the selected activity
    def clear_form():
        state["id"] = None
        set_fields("", "", "", "", "Upcoming")
        tree.selection_remove(tree.selection())
        show_message("")

    # reads the form values; raises ValueError if hours is not a number
    def read_form():
        try:
            hours = float(hours_entry.get().strip())
        except ValueError:
            raise ValueError("Credit hours must be a number.")
        return (title_entry.get(), location_entry.get(),
                date_entry.get().strip(), hours, status_box.get())

    # reloads the table and the stat cards from the database
    def refresh():
        keyword = search_var.get().strip().lower()
        rows = get_all_activities_with_counts()
        for item in tree.get_children():
            tree.delete(item)
        for act_id, title, location, date, hours, status, approved, pending in rows:
            if keyword and keyword not in title.lower() and keyword not in location.lower():
                continue
            tree.insert("", "end", iid=str(act_id), tags=(status,),
                        values=(act_id, title, location, date, hours, status,
                                f"{approved or 0} / {pending or 0}"))
        total_lbl.configure(text=str(len(rows)))
        upcoming_lbl.configure(text=str(sum(1 for r in rows if r[5] == "Upcoming")))
        pending_lbl.configure(text=str(sum((r[7] or 0) for r in rows)))

    # copies the selected row into the form
    def on_select(event=None):
        selected = tree.selection()
        if not selected:
            return
        values = tree.item(selected[0], "values")
        state["id"] = int(selected[0])
        set_fields(values[1], values[2], values[3], values[4], values[5])
        show_message("")

    # adds a new activity
    def on_add():
        try:
            add_activity(*read_form())
        except (ValueError, sqlite3.Error) as error:
            show_message(str(error), ok=False)
            return
        refresh()
        clear_form()
        show_message("Activity added.")

    # saves the changes of the selected activity
    def on_update():
        if state["id"] is None:
            show_message("Select an activity from the table first.", ok=False)
            return
        try:
            update_activity(state["id"], *read_form())
        except (ValueError, sqlite3.Error) as error:
            show_message(str(error), ok=False)
            return
        refresh()
        show_message("Activity updated.")

    # deletes the selected activity after confirmation
    def on_delete():
        if state["id"] is None:
            show_message("Select an activity from the table first.", ok=False)
            return
        if not messagebox.askyesno(
                "Delete activity",
                "Delete this activity and its registrations?\nThis cannot be undone."):
            return
        try:
            delete_activity(state["id"])
        except (ValueError, sqlite3.Error) as error:
            show_message(str(error), ok=False)
            return
        refresh()
        clear_form()
        show_message("Activity deleted.")

    buttons = ctk.CTkFrame(right, fg_color="transparent")
    buttons.pack(fill="x", padx=20, pady=(8, 20))
    buttons.grid_columnconfigure((0, 1), weight=1, uniform="btn")
    ctk.CTkButton(buttons, text="Add", height=38, corner_radius=10, fg_color=BTN,
                  hover_color=BTN_HOVER, text_color="#F7FBFA", font=(FONT, 13, "bold"),
                  command=on_add).grid(row=0, column=0, sticky="ew", padx=(0, 4), pady=4)
    ctk.CTkButton(buttons, text="Update", height=38, corner_radius=10, fg_color=MINT,
                  hover_color="#7EC7B1", text_color=TITLE, font=(FONT, 13, "bold"),
                  command=on_update).grid(row=0, column=1, sticky="ew", padx=(4, 0), pady=4)
    ctk.CTkButton(buttons, text="Delete", height=38, corner_radius=10, fg_color=BG,
                  border_width=2, border_color=RED, hover_color="#FADCD1", text_color=RED,
                  font=(FONT, 13, "bold"), command=on_delete).grid(
        row=1, column=0, sticky="ew", padx=(0, 4), pady=4)
    ctk.CTkButton(buttons, text="Clear", height=38, corner_radius=10, fg_color="transparent",
                  hover_color=BORDER, text_color=BTN, font=(FONT, 13, "bold"),
                  command=clear_form).grid(row=1, column=1, sticky="ew", padx=(4, 0), pady=4)

    tree.bind("<<TreeviewSelect>>", on_select)
    search_var.trace_add("write", lambda *args: refresh())
    refresh()

# volunteer tab: list of upcoming activities
def available_activities_page(parent):
    page = ctk.CTkFrame(parent, fg_color="transparent")
    page.pack(fill="both", expand=True)

    ctk.CTkLabel(page, text="Available Activities", font=(FONT, 28, "bold"),
                 text_color=TITLE).pack(anchor="w")
    ctk.CTkLabel(page, text="Upcoming activities you can join.",
                 font=(FONT, 14), text_color=BTN).pack(anchor="w", pady=(0, 10))

    scroll = ctk.CTkScrollableFrame(page, fg_color="transparent")
    scroll.pack(fill="both", expand=True)

    rows = get_upcoming_activities()
    if not rows:
        ctk.CTkLabel(scroll, text="No open activities right now.",
                     font=(FONT, 16, "bold"), text_color=TITLE).pack(pady=60)
        return

    for act_id, title, location, date, hours, status in rows:
        row = ctk.CTkFrame(scroll, fg_color=CARD, corner_radius=14,
                           border_width=2, border_color=BORDER)
        row.pack(fill="x", pady=6)

        # small box with the day and month
        try:
            day = datetime.strptime(date, "%Y-%m-%d")
            day_text, month_text = str(day.day), day.strftime("%b")
        except ValueError:
            day_text, month_text = date, ""
        box = ctk.CTkFrame(row, width=60, height=60, fg_color=BORDER, corner_radius=12)
        box.pack(side="left", padx=16, pady=14)
        box.pack_propagate(False)
        ctk.CTkLabel(box, text=day_text, font=(FONT, 18, "bold"),
                     text_color=TITLE).pack(pady=(8, 0))
        ctk.CTkLabel(box, text=month_text, font=(FONT, 11), text_color=TITLE).pack()

        # title and location
        info = ctk.CTkFrame(row, fg_color="transparent")
        info.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(info, text=title, font=(FONT, 16, "bold"),
                     text_color=TITLE, anchor="w").pack(fill="x")
        ctk.CTkLabel(info, text=location, font=(FONT, 13),
                     text_color=BTN, anchor="w").pack(fill="x")

        ctk.CTkLabel(row, text=f"{hours} hours", font=(FONT, 13),
                     text_color=TITLE).pack(side="right", padx=20)   

# quick test of the admin page: python -m gui.activities_view
if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    app = ctk.CTk()
    app.geometry("1100x700")
    app.configure(fg_color=BG)
    activities_page(app)
    app.mainloop()
