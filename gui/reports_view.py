import customtkinter as ctk
from models.report_model import (get_reports_summary,get_mostActive_volunteer,activities_summary)

# all used colors
lbl_color = "#162E46"
card_color= "#E9F4F0"
bordr_color = "#D4EFE6"
bag_color= "#F7FBFA"

def reports_page(parent):
    main_frame = ctk.CTkFrame(parent, fg_color=bag_color)
    main_frame.pack(fill="both",expand = True)
  
    # first frame for title of page
    title_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
    title_frame.pack(padx=10,pady=10,fill="x")
    page_title=ctk.CTkLabel(title_frame, text="Reports & Statistics", font=("Segoe UI", 20, "bold"), text_color=lbl_color)
    page_title.pack(pady=10,anchor="w")

    # second frame for total statistics
    cards_frame=ctk.CTkFrame(main_frame, fg_color="transparent")
    cards_frame.pack(padx=10, fill="x")
    cards_frame.columnconfigure((0,1,2,3), weight=1)
    cards_colors=[lbl_color,card_color,bordr_color,card_color]
    cards_titles=["Total Volunteers","Total Activities","Total Earned Hours","Total Attendance Percentage"]
    Ctitles_colors= ["white", lbl_color, lbl_color, lbl_color]
    returned_values = get_reports_summary()
    returned_values_color = ["#53B494", lbl_color, lbl_color, lbl_color]
    for i in range(4):
            card=ctk.CTkFrame(cards_frame, height=100, width=250, fg_color=cards_colors[i],
                            corner_radius=20, border_color = bordr_color, border_width=2)
            card.grid(row=0,column=i,padx=5,pady=10,sticky="nsew")
            card.propagate(False)
            cllb=ctk.CTkLabel(card, text=cards_titles[i], text_color=Ctitles_colors[i], font=("Segoe UI", 15, "bold"))
            cllb.pack(padx=10,pady=10,anchor="w")
            value = ctk.CTkLabel(card, text=returned_values[i], text_color=returned_values_color[i],
                                 font=("Segoe UI", 20, "bold"))
            value.pack(anchor="center")

    # third frame for 3 top most active volunteers
    vols_frame=ctk.CTkFrame(main_frame,fg_color="transparent")
    vols_frame.pack(padx=10,pady=10,fill="x")
    vols_frame.rowconfigure((1,2,3),weight=1)
    vols_frame.rowconfigure(0,weight=0)
    vols_frame.columnconfigure(0, weight=1)

    lbl0=ctk.CTkLabel(vols_frame, text="Volunteers leadingboard", font=("Segoe UI", 20, "bold"), text_color=lbl_color)
    lbl0.grid(row=0,padx=10,pady=5,sticky="w")
    returned_values2= get_mostActive_volunteer()
    for i in range(3):
         vol=ctk.CTkFrame(vols_frame, height=55, width=200, border_color=bordr_color
                          ,border_width=2,fg_color=card_color)
         vol.grid(row=i+1, padx=5, pady=5, sticky="ew")
         vol.columnconfigure((0,1),weight=1)
         vlbl1 = ctk.CTkLabel(vol,text=returned_values2[i][0] if i < len(returned_values2) else "---",
                              font=("Segoe UI", 20, "bold"), text_color=lbl_color)
         vlbl1.grid(row=0,column = 0, padx=30,pady=5,sticky = "w")
         vlbl2 = ctk.CTkLabel(vol,text=returned_values2[i][1] if i < len(returned_values2) else "---",
                              font=("Segoe UI", 20, "bold"), text_color=lbl_color)
         vlbl2.grid(row=0,column = 1, padx=30,pady=5,sticky = "e")

    # forth frame for title of table summary of activities
    title_table=ctk.CTkFrame(main_frame, fg_color="transparent")
    title_table.pack(padx=10, fill="x")
    lbl=ctk.CTkLabel(title_table, text="Activities Summary", font=("Segoe UI", 20, "bold"), text_color=lbl_color)
    lbl.pack(pady=10,anchor="w")

    # fifith frame for table summary of activities
    table=ctk.CTkScrollableFrame(main_frame, fg_color=card_color, corner_radius=15
                                 , border_color=bordr_color, border_width=2, )
    table.columnconfigure((0, 1, 2, 3), weight=1)
    table.pack(padx=10,pady=10,fill="both",expand=True)
    headers = ["Activity", "Status", "Registered", "Attended"]
    for i in range(4):
         head=ctk.CTkLabel(table,text=headers[i], font=("Segoe UI", 13, "bold"), text_color=lbl_color)
         head.grid(row=0,column=i)

    rows = activities_summary()
    for i in range(len(rows)):
     for col in range(4):
          ctk.CTkLabel(
               table,
               text=str(rows[i][col]),
               font=("Segoe UI", 12),
               text_color=lbl_color
          ).grid(row=i+1, column=col, pady=6, padx=5)
    
if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    root = ctk.CTk()
    root.geometry("1000x650")
    root.configure(fg_color=bag_color)
    reports_page(root)
    root.mainloop()