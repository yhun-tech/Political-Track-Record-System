import tkinter.ttk


from django.utils import tree

import io
from __init__ import *
import customtkinter as ctk
import tkinter as tk

from admin_contr import *
from manage_politicians_contr import  *
from manage_politicians_model import *
from manage_users_contr import *
from manage_users_model import *
from post_politiican_template import *




class Dashboard(ctk.CTkToplevel):
    def __init__(self,user_data):
        super().__init__()




        self.user_data = user_data
        self.user_id = user_data[0]
        self.fullname = user_data[1]
        self.email = user_data[2]
        self.password = user_data[3]
        self.username = user_data[4]
        self.created_at = user_data[5]
        self.updated_at = user_data[6]
        self.user_profile_pic = user_data[7]
        self.status = user_data[8]
        self.role = user_data[9]



        self.current_page = None
        self.current_page_frame = None

        self.title("Dashboard")

        app_width = 1366
        app_height = 780

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = int((screen_width / 2) - (app_width / 2))
        y = int((screen_height / 2) - (app_height / 2))

        self.geometry(f"{app_width}x{app_height}+{x}+{y}")



        def create_dashboard_widgets():

            # APP WIDTH = 1200
            # APP HEIGHT = 620

            # SCREEN WIDTH = 1366
            # SCREEN HEIGHT 768
            # SIDEBAR WIDTH = 200
            # MAIN CONTENT


            sidebar_width = 200
            main_content_width = 1166
            data_frame_width = 350
            header_height = 50



            # IMAGES

            self.count_user_image = ctk.CTkImage(light_image=Image.open("Icons/user-3-fill.png")
                                             , dark_image=Image.open("Icons/user-3-fill.png"),
                                                 size=(15, 15))


            self.count_post_image = ctk.CTkImage(light_image=Image.open("Icons/signpost-fill.png")
                                                 ,dark_image=Image.open("Icons/signpost-fill.png"),
                                                 size=(15, 15))
            self.count_politician_image = ctk.CTkImage(light_image=Image.open("Icons/user-2-fill.png"),
                                                       dark_image=Image.open("Icons/user-2-fill.png"),
                                                       size=(15,15))




            self.db_hero = ctk.CTkFrame(self, width=screen_width, height=screen_height,
                                             fg_color=metal_dark1, corner_radius=0)


            self.sidebar = ctk.CTkFrame(self.db_hero,fg_color=metal_dark5,
                                           width=sidebar_width,height=screen_height,corner_radius=0)

            self.h_elect_logo_img = ctk.CTkImage(Image.open("Images/HEART ELECT FULL.png"), size=(100,40))
            self.sb_logo_frame = ctk.CTkFrame(self.sidebar, fg_color=metal_dark5, width=sidebar_width, height=58)
            self.h_elect_logo = ctk.CTkLabel(self.sb_logo_frame,text="",image=self.h_elect_logo_img)

            self.sb_button_frame = ctk.CTkFrame(self.sidebar,fg_color=metal_dark5)




            # BUTTONS ========================= ========================= ========================= =========================
            self.sb_dashboard = ctk.CTkButton(self.sb_button_frame, text="Dashboard",command=lambda:open_dashboard(self,user_data),
                                              font=fnM1c, fg_color=ash_c, hover_color=moonphasec,
                                              text_color=plr_wbga, width=sidebar_width)

            self.manage_politicians = ctk.CTkButton(self.sb_button_frame, text="Manage Politicians",
                                                    command=lambda: open_manage_politicians(self,user_data),
                                                    text_color=w_f5, hover_color=moonphasec,
                                                    font=fnM1c, fg_color=metal_dark5, width=sidebar_width)

            self.manage_users = ctk.CTkButton(self.sb_button_frame, text="Manage Users",
                                              command=lambda:open_manage_users(self,user_data),
                                              font=fnM1c, fg_color=metal_dark5, text_color=w_f5,
                                              hover_color=moonphasec, width=sidebar_width)

            self.logout = ctk.CTkButton(
                self.sb_button_frame,
                text="Logout",
                command=lambda: exit_workplace(self),
                font=fnM1c,
                fg_color=metal_dark5,
                text_color=w_f5,
                hover_color=moonphasec,
                width=sidebar_width
            )

            # Pack buttons
            self.sb_logo_frame.pack_propagate(False)
            self.sb_logo_frame.pack(pady=(0, 5), padx=10)
            self.h_elect_logo.pack(pady=10,padx=10)
            self.sb_button_frame.pack(pady=20, padx=5)
            self.sb_dashboard.pack(pady=10, padx=5)
            self.manage_politicians.pack(pady=10, padx=5)
            self.manage_users.pack(pady=10, padx=5)
            self.logout.pack(pady=10,padx=5)



            # USER DATA ================  ================  ================  ================  ================




            self.db_content_frame = ctk.CTkFrame(self.db_hero,fg_color=metal_dark1,
                                                 width=main_content_width,height=screen_height,corner_radius=0)

            hd_half_width = main_content_width / 2

            self.db_header = ctk.CTkFrame(self.db_content_frame,fg_color=metal_dark5,width=main_content_width,height=60)
            self.db_header_left = ctk.CTkFrame(self.db_header,width=hd_half_width,fg_color=metal_dark5)

            self.db_header_right = ctk.CTkFrame(self.db_header, width=hd_nav_right, fg_color=metal_dark5)


            self.admin_default_image = ctk.CTkImage(light_image=Image.open("Icons/user-3-fill.png")
                                                 , dark_image=Image.open("Icons/user-3-fill.png"),
                                                 size=(15, 15))



            self.admin_profile = ctk.CTkButton(self.db_header_right,text="",image= self.admin_default_image,
                                               fg_color=metal_dark5,hover_color=ash_c,command=lambda:toggle_edit_profile(),
                                               border_width=1,corner_radius=10,
                                               width=15,height=30)

            self.admin_header_info_frame = ctk.CTkFrame(self.db_header_right,fg_color=metal_dark5,width=50)

            self.admin_username = ctk.CTkLabel(self.admin_header_info_frame ,text=self.username,font=(fn_DSM,14))
            self.admin_role = ctk.CTkLabel(self.admin_header_info_frame,text=self.role,font=(fn_DSM,12),text_color=sgn_warning)


            self.admin_profile.pack(side=ctk.RIGHT,anchor="e",padx=(10,30))
            self.admin_header_info_frame.pack(side=ctk.RIGHT,anchor="e",padx=(10),fill="y",expand=True)



            self.admin_username.pack(pady=(5,0),padx=5,anchor="e")
            self.admin_role.pack(pady=(0,5),padx=5,anchor="e")





            self.db_number_frame = ctk.CTkFrame(self.db_content_frame,fg_color=metal_dark1,width=main_content_width,height=150)






            # number of users
            self.count_user_frame = ctk.CTkFrame(self.db_number_frame,
                                                  fg_color=ash_c,width=data_frame_width,height=130)

            self.count_user_lbl_frame = ctk.CTkFrame(self.count_user_frame,fg_color=ash_c,height=30)

            self.count_user_icon = ctk.CTkLabel(self.count_user_lbl_frame,text="",image=self.count_user_image)
            self.count_user_text = ctk.CTkLabel(self.count_user_lbl_frame,text="Users",font=(fn_DSM,14),text_color=w_f5)


            self.count_user_number_frame = ctk.CTkButton(self.count_user_frame,text=count_users(),
                                                         font=(fn_DSM,16),text_color=w_f5,
                                                         fg_color=ash_c,hover_color=moonphasec,
                                                         width=data_frame_width,height=130)




            # number of posts
            self.count_post_frame = ctk.CTkFrame(self.db_number_frame,
                                                  fg_color=ash_b,width=data_frame_width,height=130)

            self.count_post_lbl_frame = ctk.CTkFrame(self.count_post_frame,fg_color=ash_b,height=30)

            self.count_post_icon = ctk.CTkLabel(self.count_post_lbl_frame,text="",image=self.count_post_image)
            self.count_post_text = ctk.CTkLabel(self.count_post_lbl_frame,text="Post",font=(fn_DSM,14),text_color=w_f5)

            self.count_post_number_frame = ctk.CTkButton(self.count_post_frame,text=count_posted_poli(),
                                                         font=(fn_DSM, 14), text_color=w_f5,
                                                         fg_color=ash_b,
                                                         hover_color=moonphasec,
                                                         width=data_frame_width,height=130)





            # number of politicians
            self.count_politicians_frame = ctk.CTkButton(self.db_number_frame,
                                                  fg_color=moonphaseb,width=data_frame_width,height=130)
            self.count_politicians_lbl_frame = ctk.CTkFrame(self.count_politicians_frame ,fg_color=moonphaseb,height=30)

            
            self.count_politicians_icon = ctk.CTkLabel(self.count_politicians_lbl_frame, text="", image=self.count_politician_image)
            self.count_politicians_text = ctk.CTkLabel(self.count_politicians_lbl_frame, text="Politicians", font=(fn_DSM, 14),
                                                text_color=w_f5)

            self.count_politicians_number_frame = ctk.CTkButton(self.count_politicians_frame, text=count_total_poli(),
                                                         font=(fn_DSM, 16),
                                                         text_color=w_f5,
                                                         fg_color=moonphaseb, hover_color=moonphasec,
                                                         width=data_frame_width, height=130)








            # TABLE SETUP ==============  ==============  ==============  ==============  ==============  ==============
            title_frame_width = main_content_width / 2


            self.db_table_frame = ctk.CTkFrame(self.db_content_frame,fg_color=metal_dark5,width=main_content_width)

            self.db_table_title_frame = ctk.CTkFrame(self.db_table_frame,fg_color=metal_dark5,height=50)

            self.db_table_title_frame_left = ctk.CTkFrame(self.db_table_title_frame,fg_color=metal_dark5,height=50,width=title_frame_width)
            self.db_table_title_frame_right = ctk.CTkFrame(self.db_table_title_frame,fg_color=metal_dark5,height=50,width=title_frame_width)



            self.db_table_a_switch = ctk.CTkButton(self.db_table_title_frame_right,text="1",
                                                   command=lambda:show_table_a(self),
                                                   width=35,fg_color=w_main_white,hover_color=moonphasec,border_width=1)
            self.db_table_b_switch = ctk.CTkButton(self.db_table_title_frame_right,text="2",
                                                   command=lambda:show_table_b(self),
                                                   width=35,fg_color=w_main_white,hover_color=moonphasec,border_width=1)
            self.db_table_c_switch = ctk.CTkButton(self.db_table_title_frame_right, text="2",
                                                   command=lambda: show_table_c(self),
                                                   width=35, fg_color=w_main_white, hover_color=moonphasec,
                                                   border_width=1)

            self.mb_table_icon = ctk.CTkImage(light_image=Image.open("Icons/user-2-fill.png"),
                                              dark_image=Image.open("Icons/user-2-fill.png"),
                                              size=(25, 25))

            self.db_table_title = ctk.CTkLabel(self.db_table_title_frame_left ,text="Politicians Table",font=(fnM2),
                                               text_color=w_f5)
            self.mb_table_icon_holder = ctk.CTkLabel(self.db_table_title_frame_left ,text="",image=self.mb_table_icon)


            self.db_table_scroll_frame = ctk.CTkFrame(self.db_table_frame)









            # END OF TABLE SETUP ==============  ==============  ==============  ==============  ==============  ==============
            # PACKING ====== ========= ==============
            self.db_hero.pack_propagate()

            self.db_hero.pack()

            self.sidebar.pack_propagate(False)
            self.sidebar.pack(side=ctk.LEFT,fill="both",expand=True)

            self.db_content_frame.pack_propagate(False)
            self.db_content_frame.pack(side=ctk.LEFT,padx=(10,0))

            self.db_header.pack_propagate(False)
            self.db_header.pack()


            self.db_header_left.pack_propagate(False)
            self.db_header_right.pack_propagate(False)


            self.db_header_left.pack(side=ctk.LEFT,padx=(5,0),pady=5)
            self.db_header_right.pack(side=ctk.LEFT)

            self.db_number_frame.grid_propagate(False)
            self.db_number_frame.pack(pady=10)




            # USER COUNT
            self.count_user_frame.pack_propagate(False)
            self.count_user_lbl_frame.pack_propagate(False)
            self.count_user_number_frame.pack_propagate(False)

            self.count_user_frame.grid(row=0,column=1,padx=(0,20),pady=(10,10))
            self.count_user_lbl_frame.pack(padx=5,pady=5,fill="x",expand=True)
            self.count_user_icon.grid(row=0,column=1,pady=5,padx=(10,2))
            self.count_user_text.grid(row=0,column=2,pady=5,padx=(2,10))

            self.count_user_number_frame.pack(padx=5,pady=(0,5),fill="both",expand=True)






            # POSTED COUNT
            self.count_post_frame.pack_propagate(False)
            self.count_post_lbl_frame.pack_propagate(False)
            self.count_post_number_frame.pack_propagate(False)

            self.count_post_frame.grid(row=0,column=2,padx=(20),pady=(10,10))
            self.count_post_lbl_frame.pack(padx=5,pady=5,fill="x",expand=True)

            self.count_post_icon.grid(row=0, column=1, pady=5, padx=(10, 2))
            self.count_post_text.grid(row=0, column=2, pady=5, padx=(2, 10))

            self.count_post_number_frame.pack(padx=5,pady=5,fill="x",expand=True)




            # TOTAL COUNT 
            self.count_politicians_frame.pack_propagate(False)
            self.count_politicians_lbl_frame.pack_propagate(False)
            self.count_politicians_number_frame.pack_propagate(False)

            
            self.count_politicians_frame.grid(row=0,column=3,padx=(20),pady=(10,10))
            self.count_politicians_lbl_frame.pack(fill="x",pady=5,padx=5)
            self.count_politicians_icon.pack(side=ctk.LEFT, pady=5,padx=(10,2))
            self.count_politicians_text.pack(side=ctk.LEFT, pady=5,padx=(2,10))

            self.count_politicians_number_frame.pack(fill="both",padx=5)





            self.db_table_frame.pack_propagate(False)
            self.db_table_frame.pack(fill="both",expand=True)
            self.db_table_title_frame.grid_propagate(False)
            self.db_table_title_frame_left.pack_propagate(False)
            self.db_table_title_frame_right.pack_propagate(False)


            self.db_table_title_frame.pack(fill="x",pady=(5,5),padx=(5,15))
            self.db_table_title_frame_left.pack(side=ctk.LEFT)
            self.mb_table_icon_holder.pack(side=ctk.LEFT,anchor="w", padx=(10, 0), pady=10)
            self.db_table_title.pack(side=ctk.LEFT,anchor="w", padx=(10,0), pady=10)



            self.db_table_title_frame_right.pack(side=ctk.LEFT)

            self.db_table_c_switch.pack(side=ctk.RIGHT, padx=(5))
            self.db_table_b_switch.pack(side=ctk.RIGHT, padx=(5))
            self.db_table_a_switch.pack(side=ctk.RIGHT,padx=(10,5))


            self.db_table_scroll_frame.pack_propagate(False)
            self.db_table_scroll_frame.pack(fill="both",expand=True)





            def post_poli_action(parent, row):
                poli_id = row[0]
                print(f"Post clicked for {row[0]}")
                open_post_poli_window(parent, poli_id=poli_id)





            def edit_poli_action(self, row):
                print(f"Edit clicked for {row[0]}")
                open_edit_politicians(self, self.user_data,row[0])


            def delete_poli_action(self, row):
                print(f"Delete clicked for {row[0]}")
                open_delete_politicians(self, self.user_data,[row[0]])

            # FIXED TEXT BUG
            def truncate_text(text, max_length=15):
                if len(text) > max_length:
                    return text[:max_length - 3] + "..."
                return text


            # SHOW TABLE A ========== ========== ========== ========== ========== ========== ==========
            def show_table_a():

                for widget in self.db_table_title_frame_right.winfo_children():
                    widget.destroy()

                self.db_table_a_switch = ctk.CTkButton(self.db_table_title_frame_right, text="1", text_color=w_f5,
                                                       command=show_table_a,font=(fn_DSM,12),
                                                       width=35, fg_color=ash_c, hover_color=moonphasec, border_width=1)
                self.db_table_b_switch = ctk.CTkButton(self.db_table_title_frame_right, text="2",  text_color=w_f5,
                                                       command=show_table_b,font=(fn_DSM,12),
                                                       width=35, fg_color=metal_dark5, hover_color=moonphasec,
                                                       border_width=1)
                self.db_table_c_switch = ctk.CTkButton(self.db_table_title_frame_right, text="3",  text_color=w_f5,
                                                       command=show_table_c,font=(fn_DSM,12),
                                                       width=35, fg_color=metal_dark5, hover_color=moonphasec,
                                                       border_width=1)
                self.db_table_d_switch = ctk.CTkButton(self.db_table_title_frame_right, text="4", text_color=w_f5,
                                                       command=show_table_d,
                                                       width=35, fg_color=metal_dark5, hover_color=moonphasec,
                                                       border_width=1)

                self.db_table_d_switch.pack(side=ctk.RIGHT, padx=5)
                self.db_table_c_switch.pack(side=ctk.RIGHT, padx=5)
                self.db_table_b_switch.pack(side=ctk.RIGHT, padx=5)
                self.db_table_a_switch.pack(side=ctk.RIGHT, padx=(10, 5))





                # Clear scroll wrapper content
                for widget in self.db_table_scroll_frame.winfo_children():
                    widget.destroy()

                self.db_table_scroll_wrapper = ctk.CTkScrollableFrame(self.db_table_scroll_frame,
                                                                      orientation="vertical",
                                                                      fg_color=metal_dark5, height=700,corner_radius=0)
                self.db_header_frame = ctk.CTkFrame(self.db_table_scroll_frame, height=50, fg_color=ash_c)

                self.db_header_profile_pic = ctk.CTkButton(self.db_header_frame,text="Profile Picture",text_color=w_f5,font=(fn_DSM,15),
                                                           fg_color=ash_c,hover_color=ash_c)
                self.db_header_fullname = ctk.CTkButton(self.db_header_frame,text="Fullname",text_color=w_f5,font=(fn_DSM,15),
                                                        fg_color=ash_c,hover_color=ash_c)
                self.db_header_party = ctk.CTkButton(self.db_header_frame,text="Party",text_color=w_f5,font=(fn_DSM,15),
                                                     fg_color=ash_c,hover_color=ash_c)
                self.db_header_position = ctk.CTkButton(self.db_header_frame,text="Position",text_color=w_f5,font=(fn_DSM,15),
                                                        fg_color=ash_c,hover_color=ash_c)
                self.db_header_state = ctk.CTkButton(self.db_header_frame,text="State",text_color=w_f5,font=(fn_DSM,15),
                                                     fg_color=ash_c,hover_color=ash_c)
                self.db_header_status = ctk.CTkButton(self.db_header_frame, text="Status", text_color=w_f5,
                                                         font=(fn_DSM, 15),
                                                         fg_color=ash_c,
                                                         width=50,
                                                         hover_color=ash_c)
                self.db_header_action = ctk.CTkButton(self.db_header_frame,text="Action",text_color=w_f5,font=(fn_DSM,15),
                                                      width=200,fg_color=ash_c,hover_color=ash_c)


                self.db_header_frame.pack_propagate(False)
                self.db_header_frame.pack(fill="both", expand=True)
                self.db_header_profile_pic.pack(fill="both",side=ctk.LEFT,anchor="w")
                self.db_header_fullname.pack(fill="both",side=ctk.LEFT,anchor="w")
                self.db_header_party.pack(fill="both",side=ctk.LEFT,anchor="w",padx=(30,0))
                self.db_header_position.pack(fill="both",side=ctk.LEFT,anchor="w")
                self.db_header_state.pack(fill="both", side=ctk.LEFT, anchor="w")

                self.db_header_status.pack(fill="both",side=ctk.LEFT,anchor="w",padx=(20,0))
                self.db_header_action.pack(fill="both", side=ctk.LEFT, anchor="w",padx=(80,0))


                self.db_table_scroll_wrapper.pack(fill="both", expand=True)

                self.image_refs = []




                # DATA
                data = select_politicians()

                for row_index, row in enumerate(data, start=1):
                    profile_pic_data = row[8]
                    fullname = row[1]
                    party = row[2]
                    position = row[3]
                    state = row[4]

                    status = row[13]

                    try:

                        image = Image.open(io.BytesIO(profile_pic_data))
                        image = image.resize((80, 80))
                        photo = ImageTk.PhotoImage(image)
                        self.image_refs.append(photo)

                        image_label = tk.Label(self.db_table_scroll_wrapper, image=photo)
                        image_label.grid(row=row_index, column=0, padx=10, pady=5)

                    except Exception as e:
                        print(f"Image load failed for {fullname}: {e}")
                        image_label = ctk.CTkLabel(self.db_table_scroll_wrapper, text="No Image")
                        image_label.grid(row=row_index, column=0, padx=10, pady=5)

                    text_values = [fullname, party, position, state,status]



                    for col_index, value in enumerate(text_values, start=1):

                        cell_width = 170 if col_index == 1 else 80

                        lbl = ctk.CTkLabel(
                            self.db_table_scroll_wrapper,
                            text=truncate_text(str(value), max_length=15),
                            text_color=w_main_white,
                            font=(fn_DSM, 14),
                            width=cell_width,
                            height=40,
                            anchor="w"
                        )


                        lbl.grid(row=row_index, column=col_index, padx=25, pady=5)

                    self.post_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Post", width=60,
                                             fg_color=plr_bluea,font=(fn_DSM,13),
                                             text_color="white", hover_color="blue",
                                             command=lambda r=row: post_poli_action(self,r))

                    edit_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Edit", width=60,
                                             fg_color=sgn_warning,font=(fn_DSM,13),
                                             text_color="white", hover_color="orange",
                                             command=lambda r=row: edit_poli_action(self, r))

                    delete_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Delete", width=60,
                                               fg_color=sgn_danger,font=(fn_DSM,13),
                                               text_color="white", hover_color="red",
                                               command=lambda r=row: delete_poli_action(self, r))


                    self.post_btn.grid(row=row_index, column=6, padx=(60, 0), pady=5, sticky="w")
                    edit_btn.grid(row=row_index, column=6, padx=(130, 0), pady=5, sticky="w")
                    delete_btn.grid(row=row_index, column=6, padx=(200, 0), pady=5, sticky="w")






                    # SHOW TABLE B ========== ========== ========== ========== ========== ========== =========
            def show_table_b():

                for widget in self.db_table_title_frame_right.winfo_children():
                    widget.destroy()

                self.db_table_a_switch = ctk.CTkButton(self.db_table_title_frame_right, text="1", text_color=w_f5,
                                                        command=show_table_a,font=(fn_DSM,12),
                                                        width=35, fg_color=metal_dark1, hover_color=moonphasec,
                                                        border_width=1)
                self.db_table_b_switch = ctk.CTkButton(self.db_table_title_frame_right, text="2",
                                                        text_color=w_f5,font=(fn_DSM,12),
                                                        command=show_table_b,
                                                        width=35, fg_color=ash_c, hover_color=moonphasec,
                                                        border_width=1)
                self.db_table_c_switch = ctk.CTkButton(self.db_table_title_frame_right, text="3",
                                                        text_color=w_f5,font=(fn_DSM,12),
                                                        command=show_table_c,
                                                        width=35, fg_color=metal_dark5, hover_color=moonphasec,
                                                        border_width=1)
                self.db_table_d_switch = ctk.CTkButton(self.db_table_title_frame_right, text="4", text_color=w_f5,
                                                       command=show_table_d,
                                                       width=35, fg_color=metal_dark5, hover_color=moonphasec,
                                                       border_width=1)


                self.db_table_d_switch.pack(side=ctk.RIGHT, padx=(10, 5))
                self.db_table_c_switch.pack(side=ctk.RIGHT, padx=5)
                self.db_table_b_switch.pack(side=ctk.RIGHT, padx=5)
                self.db_table_a_switch.pack(side=ctk.RIGHT, padx=(10, 5))



                # Clear scroll wrapper content
                for widget in self.db_table_scroll_frame.winfo_children():
                    widget.destroy()

                self.db_table_scroll_wrapper = ctk.CTkScrollableFrame(self.db_table_scroll_frame,
                                                                      orientation="vertical",
                                                                      fg_color=metal_dark5, height=700, corner_radius=0)
                self.db_header_frame = ctk.CTkFrame(self.db_table_scroll_frame, height=50, fg_color=ash_c)

                self.db_header_profile_pic = ctk.CTkButton(self.db_header_frame, text="Profile Picture",
                                                           text_color=w_f5, font=(fn_DSM, 15),
                                                           fg_color=ash_c, hover_color=ash_c)
                self.db_header_termstart = ctk.CTkButton(self.db_header_frame, text="Term Start", text_color=w_f5,
                                                        font=(fn_DSM, 15),
                                                        fg_color=ash_c, hover_color=ash_c)
                self.db_header_termend  = ctk.CTkButton(self.db_header_frame, text="Term End", text_color=w_f5,
                                                     font=(fn_DSM, 15),
                                                     fg_color=ash_c, hover_color=ash_c)
                self.db_header_website = ctk.CTkButton(self.db_header_frame, text="Website", text_color=w_f5,
                                                        font=(fn_DSM, 15),
                                                        fg_color=ash_c, hover_color=ash_c)
                self.db_header_email = ctk.CTkButton(self.db_header_frame, text="Email", text_color=w_f5,
                                                     font=(fn_DSM, 15),
                                                     fg_color=ash_c, hover_color=ash_c)
                self.db_header_exp_years = ctk.CTkButton(self.db_header_frame, text="Experience Years", text_color=w_f5,
                                                      font=(fn_DSM, 15),
                                                      fg_color=ash_c, hover_color=ash_c)
                self.db_header_action = ctk.CTkButton(self.db_header_frame, text="Actions", text_color=w_f5,
                                                      font=(fn_DSM, 15), fg_color=ash_c, hover_color=ash_c)

                self.db_header_frame.pack_propagate(False)
                self.db_header_frame.pack(fill="both", expand=True)
                self.db_header_profile_pic.pack(fill="both", side=ctk.LEFT, anchor="w")
                self.db_header_termstart.pack(fill="both", side=ctk.LEFT, anchor="w")
                self.db_header_termend.pack(fill="both", side=ctk.LEFT, anchor="w")
                self.db_header_website.pack(fill="both", side=ctk.LEFT, anchor="w")
                self.db_header_email.pack(fill="both", side=ctk.LEFT, anchor="w",padx=(20,0))
                self.db_header_exp_years.pack(fill="both",side=ctk.LEFT,anchor="w")
                self.db_header_action.pack(fill="both", side=ctk.LEFT, anchor="w",padx=(100,0))

                self.db_table_scroll_wrapper.pack(fill="both", expand=True)


                self.image_refs = []
                data = select_politicians()
                for row_index, row in enumerate(data, start=1):
                    profile_pic_data = row[8]
                    fullname = row[1]
                    term_start = row[5]
                    term_end = row[6]
                    website = row[9]
                    email = row[10]
                    experience_years = row[7]


                    try:
                        image = Image.open(io.BytesIO(profile_pic_data))
                        image = image.resize((80, 80))
                        photo = ImageTk.PhotoImage(image)
                        self.image_refs.append(photo)

                        image_label = tk.Label(self.db_table_scroll_wrapper, image=photo)
                        image_label.grid(row=row_index, column=0, padx=10, pady=5)
                    except Exception as e:

                        print(f"Image load failed for {fullname}: {e}")
                        image_label = ctk.CTkLabel(self.db_table_scroll_wrapper, text="No Image")
                        image_label.grid(row=row_index, column=0, padx=10, pady=5)

                    text_values = [term_start , term_end, website,email ,experience_years]


                    for col_index, value in enumerate(text_values, start=1):
                        lbl = ctk.CTkLabel(self.db_table_scroll_wrapper,
                                           text=truncate_text(str(value), max_length=15),
                                           text_color=w_main_white,
                                           font=(fn_DSM, 14),
                                           anchor="w")
                        lbl.grid(row=row_index, column=col_index, padx=25, pady=5)





                    # Action buttons (in column 6)
                    post_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Post", width=60,
                                             fg_color=plr_bluea, font=(fn_DSM, 13),
                                             text_color="white", hover_color="blue",
                                             command=lambda r=row: post_poli_action(self, r))

                    edit_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Edit", width=60,
                                             fg_color=sgn_warning, font=(fn_DSM, 13),
                                             text_color="white", hover_color="orange",
                                             command=lambda r=row: edit_poli_action(self, r))

                    delete_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Delete", width=60,
                                               fg_color=sgn_danger, font=(fn_DSM, 13),
                                               text_color="white", hover_color="red",
                                               command=lambda r=row: delete_poli_action(self, r))

                    post_btn.grid(row=row_index, column=6, padx=(110, 0), pady=5, sticky="w")
                    edit_btn.grid(row=row_index, column=6, padx=(180, 0), pady=5, sticky="w")
                    delete_btn.grid(row=row_index, column=6, padx=(250, 0), pady=5, sticky="w")

            def truncate_text(text, max_length=20):
                if len(text) > max_length:
                    return text[:max_length - 3] + "..."
                return text

            def show_table_c():

                for widget in self.db_table_title_frame_right.winfo_children():
                        widget.destroy()

                self.db_table_a_switch = ctk.CTkButton(self.db_table_title_frame_right, text="1", text_color=w_f5,
                                                    command=show_table_a,
                                                        width=35, fg_color=metal_dark1, hover_color=moonphasec,
                                                        border_width=1)
                self.db_table_b_switch = ctk.CTkButton(self.db_table_title_frame_right, text="2", text_color=w_f5,
                                                        command=show_table_b,
                                                        width=35, fg_color=metal_dark1, hover_color=moonphasec,
                                                        border_width=1)

                self.db_table_c_switch = ctk.CTkButton(self.db_table_title_frame_right, text="3", text_color=w_f5,
                                                        command=show_table_c,
                                                        width=35, fg_color=ash_c, hover_color=moonphasec,
                                                        border_width=1)

                self.db_table_d_switch = ctk.CTkButton(self.db_table_title_frame_right, text="4", text_color=w_f5,
                                                       command=show_table_d,
                                                       width=35, fg_color=metal_dark5, hover_color=moonphasec,
                                                       border_width=1)


                self.db_table_d_switch.pack(side=ctk.RIGHT,padx=(10,5))
                self.db_table_c_switch.pack(side=ctk.RIGHT, padx=5)
                self.db_table_b_switch.pack(side=ctk.RIGHT, padx=5)
                self.db_table_a_switch.pack(side=ctk.RIGHT, padx=(10, 5))



                for widget in self.db_table_scroll_frame.winfo_children():
                    widget.destroy()

                self.db_table_scroll_wrapper = ctk.CTkScrollableFrame(self.db_table_scroll_frame,
                                                                      orientation="vertical",
                                                                      fg_color=metal_dark5, height=700, corner_radius=0)
                self.db_header_frame = ctk.CTkFrame(self.db_table_scroll_frame, height=50, fg_color=ash_c)

                self.db_header_profile_pic = ctk.CTkButton(self.db_header_frame, text="Profile Picture",fg_color=ash_c,
                                                           text_color=w_f5, font=(fn_DSM, 15),hover_color=ash_c)
                self.db_header_soc_med = ctk.CTkButton(self.db_header_frame, text="Social Media",fg_color=ash_c,
                                                           text_color=w_f5, font=(fn_DSM, 15),hover_color=ash_c)
                self.db_header_biography = ctk.CTkButton(self.db_header_frame, text="Biography",fg_color=ash_c,
                                                       text_color=w_f5, font=(fn_DSM, 15),hover_color=ash_c)
                self.db_header_achievements = ctk.CTkButton(self.db_header_frame, text="Achievements", fg_color=ash_c,
                                                       text_color=w_f5, font=(fn_DSM, 15), hover_color=ash_c)
                self.db_header_stances = ctk.CTkButton(self.db_header_frame, text="Stances",fg_color=ash_c,
                                                         text_color=w_f5, font=(fn_DSM, 15),hover_color=ash_c)
                self.db_header_action = ctk.CTkButton(self.db_header_frame, text="Actions", text_color=w_f5,
                                                      font=(fn_DSM, 15), fg_color=ash_c, hover_color=ash_c)




                self.db_header_frame.pack_propagate(False)
                self.db_header_frame.pack(fill="both", expand=True)
                self.db_header_profile_pic.pack(fill="both", side=ctk.LEFT, anchor="w")
                self.db_header_soc_med.pack(fill="both",side=ctk.LEFT,anchor="w")
                self.db_header_biography.pack(fill="both",side=ctk.LEFT,anchor="w",padx=(10,0))
                self.db_header_achievements.pack(fill="both",side=ctk.LEFT,anchor="w",padx=(10))
                self.db_header_stances.pack(fill="both",side=ctk.LEFT,anchor="w",padx=(50,0))


                self.db_header_action.pack(fill="both", side=ctk.LEFT, anchor="w", padx=(140, 0))

                self.db_table_scroll_wrapper.pack(fill="both", expand=True)


                self.image_refs = []

                data = select_politicians()
                for row_index, row in enumerate(data, start=1):
                    profile_pic_data = row[8]
                    fullname = row[1]
                    social_media = row[11]
                    biography = row[12]
                    stances = row[14]
                    achievements = row[20]


                    try:
                        image = Image.open(io.BytesIO(profile_pic_data))
                        image = image.resize((80, 80))
                        photo = ImageTk.PhotoImage(image)
                        self.image_refs.append(photo)

                        image_label = tk.Label(self.db_table_scroll_wrapper, image=photo)
                        image_label.grid(row=row_index, column=0, padx=10, pady=5)
                    except Exception as e:

                        print(f"Image load failed for {fullname}: {e}")
                        image_label = ctk.CTkLabel(self.db_table_scroll_wrapper, text="No Image")
                        image_label.grid(row=row_index, column=0, padx=10, pady=5)

                    text_values = [social_media,biography,achievements,stances]

                    for col_index, value in enumerate(text_values, start=1):
                        # cell_width = 300 if col_index == 2 else 80

                        lbl = ctk.CTkLabel(self.db_table_scroll_wrapper,
                                           text=truncate_text(str(value), max_length=20),
                                           text_color=w_main_white,
                                           font=(fn_DSM, 14),
                                           width=150,
                                           anchor="w")
                        lbl.grid(row=row_index, column=col_index, padx=10, pady=5)


                    # Action buttons (in column 6)
                    post_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Post", width=60,
                                             fg_color=plr_bluea, font=(fn_DSM, 13),
                                             text_color="white", hover_color="blue",
                                             command=lambda r=row: post_poli_action(self, r))

                    edit_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Edit", width=60,
                                             fg_color=sgn_warning, font=(fn_DSM, 13),
                                             text_color="white", hover_color="orange",
                                             command=lambda r=row: edit_poli_action(self, r))

                    delete_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Delete", width=60,
                                               fg_color=sgn_danger, font=(fn_DSM, 13),
                                               text_color="white", hover_color="red",
                                               command=lambda r=row: delete_poli_action(self, r))

                    post_btn.grid(row=row_index, column=6, padx=(110, 0), pady=5, sticky="w")
                    edit_btn.grid(row=row_index, column=6, padx=(180, 0), pady=5, sticky="w")
                    delete_btn.grid(row=row_index, column=6, padx=(250, 0), pady=5, sticky="w")


            def show_table_d():

                for widget in self.db_table_title_frame_right.winfo_children():
                        widget.destroy()


                self.db_table_a_switch = ctk.CTkButton(self.db_table_title_frame_right, text="1", text_color=w_f5,
                                                    command=show_table_a,
                                                        width=35, fg_color=metal_dark1, hover_color=moonphasec,
                                                        border_width=1)
                self.db_table_b_switch = ctk.CTkButton(self.db_table_title_frame_right, text="2", text_color=w_f5,
                                                        command=show_table_b,
                                                        width=35, fg_color=metal_dark1, hover_color=moonphasec,
                                                        border_width=1)

                self.db_table_c_switch = ctk.CTkButton(self.db_table_title_frame_right, text="3", text_color=w_f5,
                                                        command=show_table_c,
                                                        width=35, fg_color=metal_dark5, hover_color=moonphasec,
                                                        border_width=1)

                self.db_table_d_switch = ctk.CTkButton(self.db_table_title_frame_right, text="4", text_color=w_f5,
                                                       command=show_table_d,
                                                       width=35, fg_color=ash_c, hover_color=moonphasec,
                                                       border_width=1)


                self.db_table_d_switch.pack(side=ctk.RIGHT, padx=(10, 5))
                self.db_table_c_switch.pack(side=ctk.RIGHT, padx=(10, 5))
                self.db_table_b_switch.pack(side=ctk.RIGHT, padx=5)
                self.db_table_a_switch.pack(side=ctk.RIGHT, padx=(10,5))






                for widget in self.db_table_scroll_frame.winfo_children():
                    widget.destroy()

                self.db_table_scroll_wrapper = ctk.CTkScrollableFrame(self.db_table_scroll_frame,
                                                                      orientation="vertical",
                                                                      fg_color=metal_dark5, height=700, corner_radius=0)
                self.db_header_frame = ctk.CTkFrame(self.db_table_scroll_frame, height=50, fg_color=ash_c)

                self.db_header_profile_pic = ctk.CTkButton(self.db_header_frame, text="Profile Picture",fg_color=ash_c,
                                                           text_color=w_f5, font=(fn_DSM, 15),hover_color=ash_c)
                self.db_header_age = ctk.CTkButton(self.db_header_frame, text="Age",fg_color=ash_c,
                                                           text_color=w_f5, font=(fn_DSM, 15),hover_color=ash_c)
                self.db_header_birthdate = ctk.CTkButton(self.db_header_frame, text="Birth Date",fg_color=ash_c,
                                                       text_color=w_f5, font=(fn_DSM, 15),hover_color=ash_c)
                self.db_header_birthplace = ctk.CTkButton(self.db_header_frame, text="Birth Place",fg_color=ash_c,
                                                         text_color=w_f5, font=(fn_DSM, 15),hover_color=ash_c)
                self.db_header_education = ctk.CTkButton(self.db_header_frame, text="Education", text_color=w_f5,
                                                      font=(fn_DSM, 15), fg_color=ash_c, hover_color=ash_c)
                self.db_header_action = ctk.CTkButton(self.db_header_frame, text="Action", text_color=w_f5,
                                                         font=(fn_DSM, 15), fg_color=ash_c, hover_color=ash_c)

                self.db_header_frame.pack_propagate(False)
                self.db_header_frame.pack(fill="both", expand=True)
                self.db_header_profile_pic.pack(fill="both", side=ctk.LEFT, anchor="w")
                self.db_header_age.pack(fill="both",side=ctk.LEFT,anchor="w")
                self.db_header_birthdate.pack(fill="both",side=ctk.LEFT,anchor="w",padx=(10,0))
                self.db_header_birthplace.pack(fill="both",side=ctk.LEFT,anchor="w",padx=(10,0))
                self.db_header_education.pack(fill="both", side=ctk.LEFT, anchor="w", padx=(0, 0))


                self.db_header_action.pack(fill="both", side=ctk.LEFT, anchor="w", padx=(130, 0))

                self.db_table_scroll_wrapper.pack(fill="both", expand=True)


                self.image_refs = []

                data = select_politicians()
                for row_index, row in enumerate(data, start=1):
                    profile_pic_data = row[8]
                    fullname = row[1]
                    age = row[16]
                    birthdate = row[17]
                    birthplace = row[18]
                    education = row[19]


                    try:
                        image = Image.open(io.BytesIO(profile_pic_data))
                        image = image.resize((80, 80))
                        photo = ImageTk.PhotoImage(image)
                        self.image_refs.append(photo)

                        image_label = tk.Label(self.db_table_scroll_wrapper, image=photo)
                        image_label.grid(row=row_index, column=0, padx=10, pady=5)
                    except Exception as e:

                        print(f"Image load failed for {fullname}: {e}")
                        image_label = ctk.CTkLabel(self.db_table_scroll_wrapper, text="No Image")
                        image_label.grid(row=row_index, column=0, padx=10, pady=5)

                    text_values = [age,birthdate,birthplace,education]

                    for col_index, value in enumerate(text_values, start=1):
                        cell_width = 300 if col_index == 5 else 80

                        lbl = ctk.CTkLabel(self.db_table_scroll_wrapper,
                                           text=truncate_text(str(value), max_length=15),
                                           text_color=w_main_white,
                                           font=(fn_DSM, 14),
                                           width= cell_width,
                                           anchor="w")

                        lbl.grid(row=row_index, column=col_index, padx=35, pady=5)




                    # Action buttons (in column 6)
                    post_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Post", width=60,
                                             fg_color=plr_bluea, font=(fn_DSM, 13),
                                             text_color="white", hover_color="blue",
                                             command=lambda r=row: post_poli_action(self, r))

                    edit_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Edit", width=60,
                                             fg_color=sgn_warning, font=(fn_DSM, 13),
                                             text_color="white", hover_color="orange",
                                             command=lambda r=row: edit_poli_action(self, r))

                    delete_btn = ctk.CTkButton(self.db_table_scroll_wrapper, text="Delete", width=60,
                                               fg_color=sgn_danger, font=(fn_DSM, 13),
                                               text_color="white", hover_color="red",
                                               command=lambda r=row: delete_poli_action(self, r))

                    post_btn.grid(row=row_index, column=6, padx=(110, 0), pady=5, sticky="w")
                    edit_btn.grid(row=row_index, column=6, padx=(180, 0), pady=5, sticky="w")
                    delete_btn.grid(row=row_index, column=6, padx=(250, 0), pady=5, sticky="w")







            # EDIT PROFILE
            self.clicked_profile = False
            def toggle_edit_profile():

                if self.clicked_profile:

                    self.clicked_profile = False
                    self.admin_profile.configure(fg_color=metal_dark5)
                    show_table_a()

                    for widget in self.db_table_title_frame_left.winfo_children():
                        widget.destroy()

                    self.mb_table_icon = ctk.CTkImage(light_image=Image.open("Icons/user-2-fill.png"),
                                                      dark_image=Image.open("Icons/user-2-fill.png"),
                                                      size=(25,25))

                    self.mb_table_icon_holder = ctk.CTkLabel(self.db_table_title_frame_left, text="", image=self.mb_table_icon)
                    self.poli_talbe_title_text = ctk.CTkLabel(self.db_table_title_frame_left,
                                                                text="Politicians Table", text_color=w_f5, font=(fn_DSM, 20))

                    self.mb_table_icon_holder.pack(side=ctk.LEFT,padx=(10,0),anchor="e")
                    self.poli_talbe_title_text.pack(side=ctk.LEFT, anchor="e", padx=(10,0))

                    print("UNCLICKED PROFILE")


                else:


                    self.clicked_profile = True
                    self.admin_profile.configure(fg_color=ash_c)
                    show_edit_profile()
                    print("CLICKED PROFILE")




            def show_edit_profile():

                for widget in  self.db_table_title_frame_left.winfo_children():
                    widget.destroy()




                self.edit_profile_icon = ctk.CTkImage(light_image=Image.open("Icons/edit-2-fill.png"),
                                                      dark_image=Image.open("Icons/edit-2-fill.png"),
                                                      size=(25,25))
                self.edit_profile_frame_icon_holder = ctk.CTkLabel(self.db_table_title_frame_left ,text="",image=self.edit_profile_icon)
                self.edit_profile_title_text = ctk.CTkLabel(self.db_table_title_frame_left,
                                                            text="Edit Profile",text_color=w_f5,font=(fn_DSM,20))

                self.edit_profile_frame_icon_holder.pack(side=ctk.LEFT, anchor="w", padx=(10, 0), pady=10)
                self.edit_profile_title_text.pack(side=ctk.LEFT,anchor="e",padx=10)

                for widget in self.db_table_title_frame_right.winfo_children():
                    widget.destroy()



                for widget in self.db_table_scroll_frame.winfo_children():
                    widget.destroy()




                self.edit_profile_frame = ctk.CTkFrame(self.db_table_scroll_frame,fg_color=metal_dark5,corner_radius=0)


                self.edit_input_frame  = ctk.CTkFrame(self.edit_profile_frame,height=360,fg_color=metal_dark5)
                self.edit_button_frame = ctk.CTkFrame(self.edit_profile_frame,height=50,fg_color=metal_dark5)
                self.edit_pframe_left = ctk.CTkFrame(self.edit_input_frame ,fg_color=metal_dark3)
                self.edit_pframe_right = ctk.CTkFrame(self.edit_input_frame ,fg_color=metal_dark3)
                    




                self.eye_close_icon = ctk.CTkImage(light_image=Image.open("Icons/eye-close-fill.png"),
                                                   dark_image=Image.open("Icons/eye-close-fill.png"),
                                                   size=(20, 20))
                self.eye_open_icon = ctk.CTkImage(light_image=Image.open("Icons/eye-fill.png"),
                                                  dark_image=Image.open("Icons/eye-fill.png"),
                                                  size=(20, 20))

                # INPUTS ===== ========== ===== ========== ===== ========== ===== ==========

                # left <
                self.profile_fullname = ctk.CTkEntry(self.edit_pframe_left,width=250,height=35,fg_color=metal_dark3,
                                                     text_color=w_f5,font=(fn_DSM,12),placeholder_text="Fullname")
                self.profile_username = ctk.CTkEntry(self.edit_pframe_left,width=250,height=35,fg_color=metal_dark3,
                                                     text_color=w_f5,font=(fn_DSM,12),placeholder_text="Username")
                self.profile_email = ctk.CTkEntry(self.edit_pframe_left,width=250,height=35,fg_color=metal_dark3,
                                                  text_color=w_f5,font=(fn_DSM,12),placeholder_text="Email")
                self.profile_password = ctk.CTkEntry(self.edit_pframe_left,width=250,height=35,show="•",fg_color=metal_dark3,
                                                     text_color=w_f5,font=(fn_DSM,12),placeholder_text="Password")
                self.my_pw_revealer = ctk.CTkButton(self.edit_pframe_left, command=lambda: toggle_pw_reveal(),
                                                        width=20, height=20, text="",
                                                        image=self.eye_close_icon,
                                                        fg_color=metal_dark1, border_color="grey")
                self.my_pw_revealer.place(x=407, y=275)

                self.pw_reveal = False
                def toggle_pw_reveal():
                    if self.pw_reveal:
                        self.pw_reveal = False
                        print("PASSWORD HIDDEN")

                        self.my_pw_revealer.configure(image=self.eye_close_icon)
                        self.profile_password.configure(show="•")
                    else:
                        self.pw_reveal = True
                        print("PASSWORD REVEAL")
                        self.my_pw_revealer.configure(image=self.eye_open_icon)
                        self.profile_password.configure(show="")


                # STORE IMAGE
                self.user_profile_image_path = None
                self.user_profile_image_data = None

                def select_image_and_store(self):

                    filetypes = [("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
                    file_path = filedialog.askopenfilename(title="Select Image", filetypes=filetypes)

                    if file_path:
                        self.user_profile_image_path = file_path

                        # Read binary data (optional, if you want to store the image as BLOB instead)
                        with open(file_path, "rb") as image_file:
                            self.user_profile_image_data = image_file.read()

                        pil_image = Image.open(file_path)
                        pil_image = pil_image.resize((150, 150))
                        ctk_image = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(150, 150))

                        self.poli_ctk_image = ctk_image
                        self.profile_choose_image_btn.configure(text="Image Selected")
                        self.profile_pfp_holder.configure(image=ctk_image, text="")


                        print(f"Image path stored: {file_path}")

                    else:
                        
                        self.user_profile_image_path = None
                        self.user_profile_image_data = None
                        print("No file selected.")




                # right >
                self.profile_pfp_pic_frame = ctk.CTkFrame(self.edit_pframe_right,width=250,height=200)
                self.profile_pfp_holder = ctk.CTkLabel(self.profile_pfp_pic_frame,text="",fg_color=metal_dark3)
                self.profile_choose_image_btn = ctk.CTkButton(self.edit_pframe_right,text="Select Image",
                                                              command=lambda:select_image_and_store(self),
                                                              font=(fn_DSM,14),text_color=w_f5,
                                                              width=250,height=30,fg_color=metal_dark4)

                self.edit_update_btn = ctk.CTkButton(self.edit_button_frame,width=200,height=40,text="Update",
                                                     command=lambda:update_users(self),
                                                     fg_color=ash_c,hover_color=moonphasec,text_color=w_f5,font=(fn_DSM,14))







                # PACKING ============================== ========================= ==================== ====================
                self.edit_profile_frame.pack(fill="both", expand=True)

                self.edit_input_frame.pack_propagate(False)
                self.edit_button_frame.pack_propagate(False)

                self.edit_input_frame.pack(fill="both",expand=True)
                self.edit_button_frame.pack(fill="x",expand=True)

                self.edit_pframe_left.pack(fill="both",expand=True,side=ctk.LEFT,padx=(10,5),pady=10)
                self.edit_pframe_right.pack(fill="both",expand=True,side=ctk.LEFT,padx=(5,10),pady=10)

                self.profile_fullname.pack(pady=(50, 20))
                self.profile_username.pack(pady=20)
                self.profile_email.pack(pady=20)
                self.profile_password.pack(pady=20)

                self.profile_pfp_pic_frame.pack_propagate(False)
                self.profile_pfp_pic_frame.pack(pady=(50, 10))
                self.profile_pfp_holder.pack(fill="both", expand=True, pady=5, padx=5)
                self.profile_choose_image_btn.pack(pady=20)

                self.edit_update_btn.pack(pady=(5,0))





                #  PASTE DATA ON INPUTS
                def paste_users_data(self):

                    def display_image_from_bytes(self, image_bytes,profile_set):

                        try:
                            image = Image.open(io.BytesIO(image_bytes))
                            image = image.resize((150, 150))

                            user_image = ctk.CTkImage(light_image=image, dark_image=image, size=(150, 150))
                            self.user_ctk_image = user_image


                            self.profile_pfp_holder.configure(image=user_image, text="")

                            image_bytes = self.user_profile_pic
                            profile_set = True



                        except Exception as e:
                            default_profile_image = ctk.CTkImage(light_image=Image.open("Images/Default_User_Profile.png"),
                                                                 dark_image=Image.open("Images/Default_User_Profile.png"),
                                                                 size=(150,150))

                            self.profile_pfp_holder.configure(image=default_profile_image,font=(fn_DSM,12),
                                                              text="Upload Profile Picture",text_color=w_f5)

                    # DISPLAY DATA
                    self.profile_fullname.insert(0,     self.fullname)
                    self.profile_username.insert(0, self.username)
                    self.profile_email.insert(0, self.email)
                    self.profile_password.insert(0, self.password)
                    display_image_from_bytes(self, image_bytes=self.user_profile_pic, profile_set=True)

                paste_users_data(self)




            def set_admin_pfp(self, image_bytes):

                try:
                    admin_image = Image.open(io.BytesIO(image_bytes))
                    admin_image = admin_image.resize((30, 30))

                    admin_pfp_image = ctk.CTkImage(light_image=admin_image, dark_image=admin_image, size=(20, 20))
                    self.admin_ctk_image = admin_pfp_image

                    self.admin_profile.configure(image=admin_pfp_image, text="")
                    self.admin_profile.pack()

                    image_bytes = self.user_profile_pic

                except Exception as e:

                    self.admin_profile = ctk.CTkImage(
                        light_image=Image.open("Images/Default_User_Profile.png"),
                        dark_image=Image.open("Images/Default_User_Profile.png"),
                        size=(20, 20))

            set_admin_pfp(self, image_bytes=self.user_profile_pic)


            show_table_a()

        create_dashboard_widgets()
