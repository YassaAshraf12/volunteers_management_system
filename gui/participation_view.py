from customtkinter import *
from models.participation_model import *
from models.activity_model import get_all_activities,get_upcoming_activities

def volunteer_participation_page(parent, current_user):

    user_id = current_user.get("user_id")
    def handle_register(btn, activity_id):
        if register_for_activity(user_id, activity_id):
            btn.configure(
                text="Submitted", 
                fg_color="#D9EDE6", 
                state='disabled', 
                text_color_disabled="#287D68"
            )
            show_my_participations()

    register_frame = CTkFrame(parent,fg_color="#E9F4F0")
    register_frame.pack(padx=5,pady=10,fill=BOTH,expand=True,side="top")

    register_title_lbl = CTkLabel(
    register_frame,
    text="Register For Activity",
    font=("Segoe UI", 22, "bold"),
    text_color="#162E46",
    anchor="w"
    )
    register_title_lbl.pack(fill="x",padx=10,pady=(10,2))

    register_description_lbl = CTkLabel(
    register_frame,
    text="Choose an activity and click Register.",
    font=("Segoe UI", 14,"bold"),
    text_color="#162E46",
    anchor="w"
    )
    register_description_lbl.pack(fill="x", padx=10)

    register_list_frame= CTkScrollableFrame(
        register_frame,
        fg_color="transparent",
        corner_radius=10,
        scrollbar_button_color="#B8D8CE",
        scrollbar_button_hover_color="#8FC3B0"
    )
    register_list_frame.pack(fill="both", expand=True, padx=10, pady=10)

    registered_ids = get_registered_activity_ids(user_id)
    activities = get_upcoming_activities()
    for activity in activities:
        activity_row_frame = CTkFrame(
            register_list_frame, 
            fg_color="#FFFFFF",
            corner_radius=15,
            height=60,
        )
        activity_row_frame.pack(fill="x",padx=2,pady=2, side="top")
        activity_row_frame.pack_propagate(False)

        name_lbl = CTkLabel(activity_row_frame, text=activity[1], font=("Segoe UI", 20, "bold"))
        name_lbl.pack(side="left",padx=10,pady=10)

        register_btn = CTkButton(
            activity_row_frame,
            fg_color="#287D68",
            text="Register",
            text_color="#FFFFFF",
            corner_radius=10,
            font=("Segoe UI", 18, "bold"),
            height=40,
            width=130,
            hover_color="#162E46",
        )
        if activity[0] in registered_ids:
            register_btn.configure(
                text="Submitted", 
                fg_color="#D9EDE6", 
                state='disabled', 
                text_color_disabled="#287D68"
            )
        else:
            register_btn.configure(command=lambda btn=register_btn, activity_id=activity[0]:handle_register(btn, activity_id))
        register_btn.pack(side="right",padx=5, pady=5)




    participation_frame = CTkFrame(parent,fg_color="#E9F4F0")
    participation_frame.pack(padx=5,pady=10,fill=BOTH,expand=True,side="top")
    
    participation_title_lbl = CTkLabel(
    participation_frame,
    text="My Participations",
    font=("Segoe UI", 22, "bold"),
    text_color="#162E46",
    anchor="w"
    )
    participation_title_lbl.pack(fill="x",padx=10,pady=(10,2))

    participation_description_lbl = CTkLabel(
    participation_frame,
    text="Track your registered activities and their status.",
    font=("Segoe UI", 14,"bold"),
    text_color="#162E46",
    anchor="w"
    )
    participation_description_lbl.pack(fill="x", padx=10)

    participation_list_frame= CTkScrollableFrame(
    participation_frame, 
    fg_color="transparent", 
    corner_radius=10,
    scrollbar_button_color="#B8D8CE",
    scrollbar_button_hover_color="#8FC3B0"
    )
    participation_list_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def show_my_participations():
        for widget in participation_list_frame.winfo_children():
            widget.destroy()
        my_participations = get_my_participations(user_id)
        for participation in my_participations:
            participation_row_frame = CTkFrame(
                participation_list_frame, 
                fg_color="#FFFFFF",
                corner_radius=15,
                height=60,
            )
            participation_row_frame.pack(fill="x",padx=2,pady=2, side="top")
            participation_row_frame.pack_propagate(False)
            activity_lbl =CTkLabel(
                participation_row_frame,
                text=participation[0],
                font=("Segoe UI", 13, "bold"),
                text_color="#162E46",
                corner_radius=5,
                )
            activity_lbl.pack(side="left",padx=10,pady=1,ipadx=8, ipady=10, expand=True)

            if participation[2]=='Pending':
                reg_lbl = CTkLabel(
                    participation_row_frame, 
                    text="Pending",
                    font=("Segoe UI", 13, "bold"),
                    text_color="#92400E",
                    fg_color="#FEF3C7",
                    corner_radius=20
                )
                reg_lbl.pack(side="left",padx=10,pady=1,ipadx=8, ipady=10, expand=True)
            elif participation[2]=='Approved':
                reg_lbl = CTkLabel(
                    participation_row_frame, 
                    text="Approved",
                    font=("Segoe UI", 13, "bold"),
                    text_color="#065F46",
                    fg_color="#D1FAE5",
                    corner_radius=20
                )
                reg_lbl.pack(side="left",padx=10,pady=1,ipadx=8, ipady=10, expand=True)
            else:
                reg_lbl = CTkLabel(
                    participation_row_frame, 
                    text="Rejected",
                    font=("Segoe UI", 13, "bold"),
                    text_color="#991B1B",
                    fg_color="#FEE2E2",
                    corner_radius=20
                )
                reg_lbl.pack(side="left",padx=10,pady=1,ipadx=8, ipady=10, expand=True)

            atte_lbl = CTkLabel(
                participation_row_frame,
                text=f"👤  {participation[1]} ",
                text_color="#162E46",
                corner_radius=5,
                font=("Segoe UI", 13, "bold")
            )
            atte_lbl.pack(side="left",padx=10,pady=1,ipadx=8,ipady=10,expand=True)

            hours_lbl = CTkLabel(
                participation_row_frame,
                text=f"🕒 {participation[3]} Hours ",
                text_color="#162E46",
                corner_radius=5,
                font=("Segoe UI", 13, "bold")
            )
            hours_lbl.pack(side="left",padx=10,pady=1,ipadx=8,ipady=10,expand=True)
    show_my_participations()





def admin_participation_page(parent):

    def handle_request(participation_id, status, row):
        if update_registration_status(participation_id, status):
            row.destroy()
            if status == "Approved" and activity_name:
                show_participants(activity_menu.get())

    def handle_attendance(p_id, status):
        if update_attendance_and_hours(p_id, status):
            selected_name = activity_menu.get()
            show_participants(selected_name)

    pending_frame = CTkFrame(parent,fg_color="#E9F4F0")
    pending_frame.pack(padx=5,pady=10,fill=BOTH,expand=True,side="top")

    pending_title_lbl = CTkLabel(
        pending_frame,
        text="Pending Requests",
        font=("Segoe UI", 22, "bold"),
        text_color="#162E46",
        anchor="w"
    )
    pending_title_lbl.pack(fill="x",padx=10,pady=(10,2))

    pending_description_lbl = CTkLabel(
        pending_frame,
        text="Review and approve or reject volunteer registrations.",
        font=("Segoe UI", 14,"bold"),
        text_color="#162E46",
        anchor="w"
    )
    pending_description_lbl.pack(fill="x", padx=10)

    pending_list_frame= CTkScrollableFrame(
        pending_frame, 
        fg_color="transparent", 
        corner_radius=10,
        scrollbar_button_color="#B8D8CE",
        scrollbar_button_hover_color="#8FC3B0"
        )
    pending_list_frame.pack(fill="both", expand=True, padx=10, pady=10)

    requests = get_pending_requests()
    for request in requests:
        pending_row_frame = CTkFrame(
                pending_list_frame, 
                fg_color="#FFFFFF",
                corner_radius=15,
                height=60,
            )
        pending_row_frame.pack(fill="x",padx=2,pady=2, side="top")
        pending_row_frame.pack_propagate(False)

        activity_name_lbl =CTkLabel(
                pending_row_frame,
                text=f" 🎯  {request[2]}",
                font=("Segoe UI", 20, "bold"),
                text_color="#162E46",
                corner_radius=5,
                width=250,
                anchor="w"
            )
        activity_name_lbl.pack(side="left",padx=(0,10),pady=1,ipadx=10, ipady=10)

        volunteer_name_lbl =CTkLabel(
                pending_row_frame,
                text=f" 👤 {request[1]}",
                font=("Segoe UI", 20, "bold"),
                text_color="#162E46",
                corner_radius=5,
                anchor="w"
            )
        volunteer_name_lbl.pack(side="left",padx=(0,10),pady=1,ipadx=10, ipady=10,expand=True)

        approve_btn = CTkButton(
            pending_row_frame,
            fg_color="#287D68",
            text="Approve",
            text_color="#FFFFFF",
            corner_radius=10,
            font=("Segoe UI", 18, "bold"),
            height=40,
            width=130,
            hover_color="#162E46",
            command=lambda participation_id=request[0], status='Approved', row=pending_row_frame:handle_request(participation_id, status, row)
            )
        approve_btn.pack(side="right", padx=10, pady=10)

        reject_btn = CTkButton(
            pending_row_frame,
            fg_color="#FEE2E2",
            text="Reject",
            text_color="#991B1B",
            corner_radius=10,
            font=("Segoe UI", 18, "bold"),
            height=40,
            width=130,
            hover_color="#FECACA",
            command=lambda participation_id=request[0], status='Rejected', row=pending_row_frame:handle_request(participation_id, status, row)
            )
        reject_btn.pack(side="right",padx=10, pady=10)



    participants_frame = CTkFrame(parent,fg_color="#E9F4F0")
    participants_frame.pack(padx=5,pady=10,fill=BOTH,expand=True,side="top")

    
    participants_title_lbl = CTkLabel(
        participants_frame,
        text="Activity Participants",
        font=("Segoe UI", 22, "bold"),
        text_color="#162E46",
        anchor="w"
    )
    participants_title_lbl.pack(fill="x",padx=10,pady=(10,2))

    participation_header_frame = CTkFrame(
            participants_frame, 
            fg_color="transparent",
            corner_radius=15,
            height=60,
        )
    participation_header_frame.pack(fill="x",padx=2,pady=2, side="top")
    participation_header_frame.pack_propagate(False)

    participants_description_lbl = CTkLabel(
        participation_header_frame,
        text="Mark attendance and view earned hours for participants.",
        font=("Segoe UI", 14,"bold"),
        text_color="#162E46",
        anchor="w",
        width=130
    )
    participants_description_lbl.pack(side="left", padx=10)

    activities = get_all_activities()
    activity_name = []
    activity_ids = {}
    for activity in activities:
        activity_name.append(activity[1])
        activity_ids[activity[1]]= activity[0]

    def show_participants(selected_name):
        if selected_name not in activity_ids:
            return
        for widget in participants_list_frame.winfo_children():
            widget.destroy() 
        activity_id =activity_ids[selected_name]
        participants = get_activity_participants(activity_id)
        for participant in participants:
            participant_row_frame = CTkFrame(
                participants_list_frame, 
                fg_color="#FFFFFF",
                corner_radius=15,
                height=60,
            )
            participant_row_frame.pack(fill="x",padx=2,pady=2, side="top")
            participant_row_frame.pack_propagate(False)

            participant_name_lbl =CTkLabel(
                participant_row_frame,
                text=f"  👤 {participant[3]}",
                font=("Segoe UI", 14, "bold"),
                text_color="#162E46",
                corner_radius=5,
                anchor="w",
                width=170
            )
            participant_name_lbl.pack(side="left",padx=10,pady=1,ipadx=10, ipady=10)

            attended_btn = CTkButton(
                participant_row_frame,
                fg_color="#287D68",
                text='Attended',
                text_color="#FFFFFF",
                corner_radius=10,
                font=("Segoe UI", 13, "bold"),
                height=40,
                width=95,
                hover_color="#162E46",
                command=lambda p_id=participant[0]: handle_attendance(p_id, 'Attended')
            )
            attended_btn.pack(side="left",padx=10, pady=10, expand=True)

            absent_btn = CTkButton(
                participant_row_frame,
                fg_color="#FEE2E2",
                text="Absent",
                text_color="#991B1B",
                corner_radius=10,
                font=("Segoe UI", 13, "bold"),
                height=40,
                width=95,
                hover_color="#FECACA",
                command=lambda p_id=participant[0]: handle_attendance(p_id, 'Absent')
            )
            absent_btn.pack(side="left",padx=10, pady=10, expand=True)

            if participant[1] in ['Attended','Absent']:
                attended_btn.configure(state='disabled')
                absent_btn.configure(state='disabled')

            hours_lbl = CTkLabel(
                participant_row_frame,
                text=f"🕒  + {participant[2]} Hours ",
                text_color="#162E46",
                corner_radius=5,
                font=("Segoe UI", 13, "bold"),
                width=110,
                anchor="e"
            )
            hours_lbl.pack(side="left",padx=10,pady=1,ipadx=10,ipady=10,expand=True)

    activity_menu = CTkOptionMenu(
        participation_header_frame, 
        values=activity_name if activity_name else ["No activities"],
        fg_color="#B8D8CE",
        button_color="#287D68",
        button_hover_color="#162E46",
        text_color="#162E46",
        font=("Segoe UI", 16, "bold"),
        width=300,
        height=45,
        corner_radius=15,
        anchor="center",
        dropdown_text_color="#162E46",
        dropdown_hover_color="#D9EDE6",
        command = show_participants
        )
    activity_menu.pack(side="right",padx=10)

    participants_list_frame= CTkScrollableFrame(
        participants_frame, 
        fg_color="transparent", 
        corner_radius=10,
        scrollbar_button_color="#B8D8CE",
        scrollbar_button_hover_color="#8FC3B0"
        )
    participants_list_frame.pack(fill="both", expand=True, padx=10, pady=10)

    if activity_name:
        show_participants(activity_name[0])
