from tkinter import messagebox
import customtkinter as ctk
from models.volunteer_model import (
    add_volunteer,
    delete_volunteer,
    get_skills_list,
    get_volunteers,
    update_volunteer,
)


def volunteers_view(parent):
    selected_volunteer = {"data": None}
    row_widgets = {}

    # Main container inside tab content_frame
    root_frame = ctk.CTkFrame(parent, fg_color="transparent")
    root_frame.pack(fill="both", expand=True)

    # Header card with title and add button
    header_card = ctk.CTkFrame(
        root_frame,
        fg_color="#E9F4F0",
        corner_radius=14,
        border_width=2,
        border_color="#D4EFE6",
    )
    header_card.pack(fill="x", pady=(0, 12))

    ctk.CTkLabel(
        header_card,
        text="Volunteers Management",
        font=("Segoe UI", 20, "bold"),
        text_color="#162E46",
    ).pack(side="left", padx=20, pady=14)

    ctk.CTkButton(
        header_card,
        text="+ Add Volunteer",
        height=36,
        corner_radius=8,
        fg_color="#287D68",
        hover_color="#162E46",
        text_color="#F7FBFA",
        font=("Segoe UI", 13, "bold"),
        command=lambda: open_volunteer_modal(mode="add"),
    ).pack(side="right", padx=20, pady=14)

    # Filter and action bar
    filter_card = ctk.CTkFrame(
        root_frame,
        fg_color="#E9F4F0",
        corner_radius=14,
        border_width=2,
        border_color="#D4EFE6",
    )
    filter_card.pack(fill="x", pady=(0, 12))

    ctk.CTkLabel(
        filter_card,
        text="Search:",
        font=("Segoe UI", 13, "bold"),
        text_color="#162E46",
    ).pack(side="left", padx=(16, 6), pady=12)

    search_var = ctk.StringVar()
    search_entry = ctk.CTkEntry(
        filter_card,
        textvariable=search_var,
        placeholder_text="Name, username, or phone...",
        width=230,
        height=34,
        corner_radius=8,
        fg_color="#F7FBFA",
        border_color="#D4EFE6",
        text_color="#162E46",
        font=("Segoe UI", 12),
    )
    search_entry.pack(side="left", padx=(0, 12), pady=12)
    search_entry.bind("<KeyRelease>", lambda _e: refresh_rows())

    ctk.CTkLabel(
        filter_card,
        text="Skill:",
        font=("Segoe UI", 13, "bold"),
        text_color="#162E46",
    ).pack(side="left", padx=(0, 6), pady=12)

    skill_var = ctk.StringVar(value="All")
    skill_menu = ctk.CTkOptionMenu(
        filter_card,
        variable=skill_var,
        values=["All"],
        width=160,
        height=34,
        corner_radius=8,
        fg_color="#F7FBFA",
        button_color="#287D68",
        button_hover_color="#162E46",
        dropdown_fg_color="#F7FBFA",
        dropdown_hover_color="#D4EFE6",
        dropdown_text_color="#162E46",
        text_color="#162E46",
        font=("Segoe UI", 12, "bold"),
        command=lambda _val: refresh_rows(),
    )
    skill_menu.pack(side="left", padx=(0, 10), pady=12)

    ctk.CTkButton(
        filter_card,
        text="Reset",
        width=85,
        height=34,
        corner_radius=8,
        fg_color="#287D68",
        hover_color="#162E46",
        text_color="#F7FBFA",
        font=("Segoe UI", 12, "bold"),
        command=lambda: reset_filters(),
    ).pack(side="left", padx=(0, 12), pady=12)

    delete_btn = ctk.CTkButton(
        filter_card,
        text="Delete",
        width=90,
        height=34,
        corner_radius=8,
        fg_color="#287D68",
        hover_color="#162E46",
        text_color="#F7FBFA",
        font=("Segoe UI", 12, "bold"),
        command=lambda: on_delete(),
    )
    delete_btn.pack(side="right", padx=(6, 16), pady=12)

    edit_btn = ctk.CTkButton(
        filter_card,
        text="Edit",
        width=90,
        height=34,
        corner_radius=8,
        fg_color="#287D68",
        hover_color="#162E46",
        text_color="#F7FBFA",
        font=("Segoe UI", 12, "bold"),
        command=lambda: on_edit(),
    )
    edit_btn.pack(side="right", padx=6, pady=12)

    # Table card container
    table_card = ctk.CTkFrame(
        root_frame,
        fg_color="#E9F4F0",
        corner_radius=14,
        border_width=2,
        border_color="#D4EFE6",
    )
    table_card.pack(fill="both", expand=True)

    # Table column headers
    headers_bar = ctk.CTkFrame(table_card, fg_color="#162E46", corner_radius=10)
    headers_bar.pack(fill="x", padx=12, pady=(12, 6))

    col_specs = [
        ("ID", 70),
        ("Full Name", 190),
        ("Username", 150),
        ("Phone", 140),
        ("Skills", 220),
        ("Hours", 90),
    ]
    for idx, (label, width) in enumerate(col_specs):
        headers_bar.grid_columnconfigure(idx, weight=1 if label in ("Full Name", "Skills") else 0)
        ctk.CTkLabel(
            headers_bar,
            text=label,
            width=width,
            font=("Segoe UI", 12, "bold"),
            text_color="#F7FBFA",
            anchor="center",
        ).grid(row=0, column=idx, padx=6, pady=8, sticky="ew")

    # Scrollable rows container
    rows_scroll = ctk.CTkScrollableFrame(
        table_card,
        fg_color="#F7FBFA",
        corner_radius=10,
        border_width=1,
        border_color="#D4EFE6",
    )
    rows_scroll.pack(fill="both", expand=True, padx=12, pady=(0, 12))

    def select_row(volunteer):
        selected_volunteer["data"] = volunteer
        for uid, frame in row_widgets.items():
            if not frame.winfo_exists():
                continue
            if uid == volunteer["user_id"]:
                frame.configure(fg_color="#D4EFE6")
            else:
                frame.configure(fg_color="#F7FBFA")

    def open_volunteer_modal(mode="add", volunteer=None):
        is_edit = mode == "edit" and volunteer is not None

        modal = ctk.CTkToplevel(root_frame)
        modal.title("Edit Volunteer" if is_edit else "Add Volunteer")
        modal.geometry("430x550")
        modal.minsize(430, 550)
        modal.configure(fg_color="#F7FBFA")
        modal.transient(root_frame.winfo_toplevel())
        modal.grab_set()

        card = ctk.CTkFrame(
            modal,
            fg_color="#E9F4F0",
            corner_radius=14,
            border_width=2,
            border_color="#D4EFE6",
        )
        card.pack(fill="both", expand=True, padx=16, pady=16)

        ctk.CTkLabel(
            card,
            text="Edit Volunteer" if is_edit else "Add New Volunteer",
            font=("Segoe UI", 18, "bold"),
            text_color="#162E46",
        ).pack(pady=(16, 12))

        def make_field(label_text, default_value="", is_password=False):
            ctk.CTkLabel(
                card,
                text=label_text,
                font=("Segoe UI", 12, "bold"),
                text_color="#162E46",
                anchor="w",
            ).pack(fill="x", padx=24, pady=(4, 2))

            entry = ctk.CTkEntry(
                card,
                height=34,
                corner_radius=8,
                fg_color="#F7FBFA",
                border_color="#D4EFE6",
                text_color="#162E46",
                font=("Segoe UI", 12),
                show="*" if is_password else "",
            )
            if default_value:
                entry.insert(0, str(default_value))
            entry.pack(fill="x", padx=24, pady=(0, 4))
            return entry

        full_name_entry = make_field(
            "Full Name *", volunteer["full_name"] if is_edit else ""
        )
        username_entry = make_field(
            "Username *", volunteer["username"] if is_edit else ""
        )
        password_entry = make_field(
            "Password (leave blank to keep current)" if is_edit else "Password *",
            "",
            is_password=True,
        )
        phone_entry = make_field(
            "Phone", volunteer["phone"] if is_edit and volunteer["phone"] else ""
        )
        skills_entry = make_field(
            "Skills (comma separated)",
            volunteer["skills"] if is_edit and volunteer["skills"] else "",
        )

        def submit_form():
            full_name = full_name_entry.get()
            username = username_entry.get()
            password = password_entry.get()
            phone = phone_entry.get()
            skills = skills_entry.get()

            if is_edit:
                ok, msg = update_volunteer(
                    volunteer["user_id"],
                    full_name,
                    username,
                    phone=phone,
                    skills=skills,
                    password=password,
                )
            else:
                ok, msg = add_volunteer(
                    full_name,
                    username,
                    password,
                    phone=phone,
                    skills=skills,
                )

            if not ok:
                messagebox.showwarning("Warning", msg, parent=modal)
                return

            messagebox.showinfo("Success", msg, parent=modal)
            modal.destroy()
            selected_volunteer["data"] = None
            load_volunteers()

        btn_row = ctk.CTkFrame(card, fg_color="transparent")
        btn_row.pack(fill="x", padx=24, pady=(14, 16))

        ctk.CTkButton(
            btn_row,
            text="Save Changes" if is_edit else "Add Volunteer",
            height=36,
            corner_radius=8,
            fg_color="#287D68",
            hover_color="#162E46",
            text_color="#F7FBFA",
            font=("Segoe UI", 13, "bold"),
            command=submit_form,
        ).pack(side="left", expand=True, fill="x", padx=(0, 6))

        ctk.CTkButton(
            btn_row,
            text="Cancel",
            height=36,
            corner_radius=8,
            fg_color="#162E46",
            hover_color="#287D68",
            text_color="#F7FBFA",
            font=("Segoe UI", 13, "bold"),
            command=modal.destroy,
        ).pack(side="right", expand=True, fill="x", padx=(6, 0))

    def on_edit():
        vol = selected_volunteer["data"]
        if not vol:
            messagebox.showwarning("Warning", "Please select a volunteer first.")
            return
        open_volunteer_modal(mode="edit", volunteer=vol)

    def on_delete():
        vol = selected_volunteer["data"]
        if not vol:
            messagebox.showwarning("Warning", "Please select a volunteer first.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete '{vol['full_name']}'?",
        )
        if not confirm:
            return

        ok, msg = delete_volunteer(vol["user_id"])
        if not ok:
            messagebox.showwarning("Warning", msg)
            return

        messagebox.showinfo("Success", msg)
        selected_volunteer["data"] = None
        load_volunteers()

    def reset_filters():
        search_var.set("")
        skill_var.set("All")
        refresh_rows()

    def refresh_rows():
        for child in rows_scroll.winfo_children():
            child.destroy()
        row_widgets.clear()

        data = get_volunteers(search_var.get(), skill_var.get())
        current_selected_id = (
            selected_volunteer["data"]["user_id"]
            if selected_volunteer["data"]
            else None
        )

        if not data:
            selected_volunteer["data"] = None
            ctk.CTkLabel(
                rows_scroll,
                text="No volunteers found.",
                font=("Segoe UI", 13),
                text_color="#162E46",
            ).pack(pady=24)
            return

        still_exists = False
        for v in data:
            is_sel = v["user_id"] == current_selected_id
            if is_sel:
                selected_volunteer["data"] = v
                still_exists = True

            row_frame = ctk.CTkFrame(
                rows_scroll,
                fg_color="#D4EFE6" if is_sel else "#F7FBFA",
                corner_radius=8,
                border_width=1,
                border_color="#D4EFE6",
            )
            row_frame.pack(fill="x", pady=3, padx=2)
            row_widgets[v["user_id"]] = row_frame

            values = [
                (str(v["user_id"]), 70),
                (v["full_name"] or "-", 190),
                (v["username"] or "-", 150),
                (v["phone"] or "-", 140),
                (v["skills"] or "-", 220),
                (str(v["total_hours"]), 90),
            ]

            for idx, (val_text, width) in enumerate(values):
                row_frame.grid_columnconfigure(
                    idx, weight=1 if idx in (1, 4) else 0
                )
                lbl = ctk.CTkLabel(
                    row_frame,
                    text=val_text,
                    width=width,
                    font=("Segoe UI", 12),
                    text_color="#162E46",
                    anchor="center",
                )
                lbl.grid(row=0, column=idx, padx=6, pady=8, sticky="ew")
                lbl.bind("<Button-1>", lambda _e, item=v: select_row(item))

            row_frame.bind("<Button-1>", lambda _e, item=v: select_row(item))

        if not still_exists:
            selected_volunteer["data"] = None

    def load_volunteers():
        current_skill = skill_var.get()
        skills_vals = ["All"] + get_skills_list()
        skill_menu.configure(values=skills_vals)
        if current_skill not in skills_vals:
            skill_var.set("All")
        refresh_rows()

    load_volunteers()
