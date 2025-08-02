from __init__ import  *
from manage_users_model import *
from manage_users import *

import customtkinter as ctk
from PIL import Image, ImageTk
import io
import tkinter as tk
from tkinter import  filedialog



from tkinter import ttk


def suspend_users_action(self,row):
    print(f"Suspend Clicked for{row[0]}")

def edit_users_action(self, row):
    print(f"Edit clicked for {row[0]}")
    user_id = row[0]
    show_edit_user(self,user_id)


def delete_users_action(self, row):
    print(f"Delete clicked for {row[0]}")
    user_id = row[0]
    show_delete_user(self, user_id)





def show_edit_user(self,user_id):

    data = select_users_by_id(user_id)

    for row in data:
        self.user_id = row[0]
        self.fullname = row[1]
        self.email = row[2]
        self.password_hash = row[3]
        self.username = row[4]
        self.created_at = row[5]
        self.updated_at = row[6]
        self.user_profile_pic = row[7]
        self.status = row[8]
        self.role = row[9]

    main_content_width =  1166
    hd_nav = main_content_width / 2
    hd_nav_left_left = hd_nav / 2
    hd_nav_left_right = hd_nav / 2

    for widget in self.manage_user_header_left.winfo_children():
        widget.destroy()


    self.header_left_left = ctk.CTkFrame(self.manage_user_header_left,fg_color=metal_dark1,width=hd_nav_left_left)
    self.edit_user_top_prompt = ctk.CTkLabel(self.header_left_left,
                                             text=f"You're Editing {self.fullname}", text_color=w_f5,
                                             font=("Poppins", 16))


    self.header_left_right = ctk.CTkFrame(self.manage_user_header_left,fg_color=metal_dark1,width=hd_nav_left_left)
    self.edit_user_btn = ctk.CTkButton(self.header_left_right, text="Edit Users",width=100, command=lambda:show_edit_user(self,user_id),
                                       fg_color=metal_dark1,hover_color=ash_c,
                                       text_color=w_f5, font=(fn_DSM, 12),border_width=1)

    self.return_t_table_btn = ctk.CTkButton(self.header_left_right, text="Return To Table",command=lambda:show_users_table_a(self),
                                       fg_color=metal_dark1,hover_color=ash_c,width=100,
                                       text_color=w_f5, font=(fn_DSM, 12))







    # HEADER PACKING
    self.header_left_left.pack_propagate(False)
    self.header_left_right.pack_propagate(False)
    self.header_left_left.pack(fill="y",expand=True,side=ctk.LEFT)
    self.header_left_right.pack(fill="y",expand=True,side=ctk.LEFT)


    self.edit_user_top_prompt.pack(anchor="w", side=ctk.LEFT, padx=15, pady=10)
    self.edit_user_btn.pack(anchor="e", side=ctk.RIGHT, padx=(10,20), pady=10)
    self.return_t_table_btn.pack(anchor="e", side=ctk.RIGHT,padx=(10, 10),pady=10)



    for widget in self.main_title_frame_left.winfo_children():
        widget.destroy()


    for widget in self.main_title_frame_right.winfo_children():
        widget.destroy()



    for widget in self.main_title_frame.winfo_children():
        widget.destroy()

    self.edit_icon = ctk.CTkImage(light_image=Image.open("Icons/edit-2-fill.png"),
                                  dark_image=Image.open("Icons/edit-2-fill.png"),
                                  size=(25,25))

    self.edit_icon_holder = ctk.CTkLabel(self.main_title_frame,text="",image=self.edit_icon)
    self.edit_user_title = ctk.CTkLabel(self.main_title_frame,text="Edit User",text_color=w_f5,font=(fn_DSM,20))




    # MAIN TITLE FRAME PACKING
    self.edit_icon_holder.pack(anchor="w",side=ctk.LEFT,padx=(10,0))
    self.edit_user_title.pack(anchor="w",side=ctk.LEFT,padx=10)


    for widget in self.mg_user_table_frame.winfo_children():
        widget.destroy()

    self.user_edit_input_frame = ctk.CTkFrame(self.mg_user_table_frame,fg_color=metal_dark5,height=500)
    self.user_edit_input_left = ctk.CTkFrame(self.user_edit_input_frame,width=hd_nav,fg_color=metal_dark1)
    self.user_edit_input_right = ctk.CTkFrame(self.user_edit_input_frame, width=hd_nav, fg_color=metal_dark1)




    self.profile_fullname = ctk.CTkEntry(self.user_edit_input_left,width=250,height=40,placeholder_text="Fullname",
                                         text_color=w_f5,font=(fn_DSM,12))
    self.profile_username = ctk.CTkEntry(self.user_edit_input_left, width=250, height=40,placeholder_text="Username",
                                         text_color=w_f5,font=(fn_DSM,12))
    self.profile_email = ctk.CTkEntry(self.user_edit_input_left,width=250,height=40,placeholder_text="Email",
                                         text_color=w_f5,font=(fn_DSM,12))
    self.profile_password = ctk.CTkEntry(self.user_edit_input_left,width=250,height=40,placeholder_text="Password",
                                         text_color=w_f5,font=(fn_DSM,12),show="•")


    self.profile_pic_frame = ctk.CTkFrame(self.user_edit_input_right,width=250,height=200)
    self.user_image_holder = ctk.CTkLabel(self.profile_pic_frame,text="",corner_radius=10,
                                          text_color=w_f5,font=(fn_DSM,12),fg_color=metal_dark1)
    self.user_select_image_btn = ctk.CTkButton(self.user_edit_input_right,command=lambda:select_image_and_store(self),
                                               fg_color=metal_dark4,width=250,height=30,
                                               text_color=w_f5,text="Select Image")




    self.user_edit_btn_frame = ctk.CTkFrame(self.mg_user_table_frame,height=40,fg_color=metal_dark5)
    self.user_edit_btn = ctk.CTkButton(self.user_edit_btn_frame,command=lambda:update_general_users(self),
                                       height=40,width=200,text="Update",
                                       fg_color=ash_c,hover_color=moonphasec)





    # MG USER EDIT INPUTS PACKING
    self.user_edit_input_frame.pack_propagate(False)
    self.user_edit_btn_frame.pack_propagate(False)

    self.user_edit_input_frame.pack(fill="both",expand=True)

    self.user_edit_input_left.pack_propagate(False)
    self.user_edit_input_right.pack_propagate(False)
    self.user_edit_input_left.pack(side=ctk.LEFT,fill="both",padx=(10,5),pady=10)
    self.user_edit_input_right.pack(side=ctk.RIGHT,fill="both",padx=(5,10),pady=10)

    self.profile_fullname.pack(pady=(100,20))
    self.profile_username.pack(pady=20)
    self.profile_email.pack(pady=20)
    self.profile_password.pack(pady=20)


    self.profile_pic_frame.pack_propagate(False)
    self.profile_pic_frame.pack(pady=(100,10))
    self.user_image_holder.pack(fill="both",expand=True,pady=5,padx=5)
    self.user_select_image_btn.pack(pady=(10,20))

    self.user_edit_btn_frame.pack(fill="both",expand=True,padx=10)
    self.user_edit_btn.pack(pady=20)





    # STORE IMAGE
    self.user_profile_image_path = None
    self.user_profile_image_data = None

    def select_image_and_store(self):

        filetypes = [("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
        file_path = filedialog.askopenfilename(title="Select Image", filetypes=filetypes)

        if file_path:
            self.user_profile_image_path = file_path

            with open(file_path, "rb") as image_file:
                self.user_profile_image_data = image_file.read()

            # Load and display image
            pil_image = Image.open(file_path)
            pil_image = pil_image.resize((150, 150))
            ctk_image = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(150, 150))

            self.user_ctk_image = ctk_image

            self.user_image_holder.configure(text="Image Selected")
            self.user_image_holder.configure(image=ctk_image, text="")

            print(f"Image path stored: {file_path}")

        else:

            self.user_profile_image_path = None
            self.user_profile_image_data = None
            print("No file selected.")



    #  PASTE DATA ON INPUTS
    def paste_users_data(self):


        def display_image_from_bytes(self, image_bytes, profile_set):

            try:
                image = Image.open(io.BytesIO(image_bytes))
                image = image.resize((150, 150))

                user_image = ctk.CTkImage(light_image=image, dark_image=image, size=(150, 150))
                self.user_ctk_image = user_image

                self.user_image_holder.configure(image=user_image, text="")

                image_bytes = self.user_profile_pic
                profile_set = True

            except Exception as e:
                default_profile_image = ctk.CTkImage(light_image=Image.open("Images/Default_User_Profile.png"),
                                                     dark_image=Image.open("Images/Default_User_Profile.png"),
                                                     size=(150, 150))

                self.user_image_holder.configure(image=default_profile_image, font=(fn_DSM, 12),
                                                  text="Upload Profile Picture", text_color=w_f5)

        # DISPLAY DATA
        self.profile_fullname.insert(0, self.fullname)
        self.profile_username.insert(0, self.username)
        self.profile_email.insert(0, self.email)
        self.profile_password.insert(0, self.password_hash)

        display_image_from_bytes(self, image_bytes=self.user_profile_pic, profile_set=True)

    paste_users_data(self)




def show_delete_user(self,user_id):



    data = select_users_by_id(user_id)

    for row in data:
        self.user_id = row[0]
        self.fullname = row[1]
        self.email = row[2]
        self.password_hash = row[3]
        self.username = row[4]
        self.created_at = row[5]
        self.updated_at = row[6]
        self.user_profile_pic = row[7]
        self.status = row[8]
        self.role = row[9]

    main_content_width = 1166
    hd_nav = main_content_width / 2
    hd_nav_left_left = hd_nav / 2
    hd_nav_left_right = hd_nav / 2

    for widget in self.manage_user_header_left.winfo_children():
        widget.destroy()

    self.header_left_left = ctk.CTkFrame(self.manage_user_header_left, fg_color=metal_dark1, width=hd_nav_left_left)
    self.delete_user_top_prompt = ctk.CTkLabel(self.header_left_left,
                                             text=f"You're Deleting {self.fullname}", text_color=w_f5,
                                             font=("Poppins", 16))

    self.header_left_right = ctk.CTkFrame(self.manage_user_header_left, fg_color=metal_dark1, width=hd_nav_left_left)
    self.delete_user_btn = ctk.CTkButton(self.header_left_right, text="Delete Users", width=100,
                                       command=lambda: show_delete_user(self, user_id),
                                       fg_color=metal_dark1, hover_color=ash_c,
                                       text_color=w_f5, font=(fn_DSM, 12), border_width=1)

    self.return_t_table_btn = ctk.CTkButton(self.header_left_right, text="Return To Table",
                                            command=lambda: show_users_table_a(self),
                                            fg_color=metal_dark1, hover_color=ash_c, width=100,
                                            text_color=w_f5, font=(fn_DSM, 12))

    # HEADER PACKING
    self.header_left_left.pack_propagate(False)
    self.header_left_right.pack_propagate(False)
    self.header_left_left.pack(fill="y", expand=True, side=ctk.LEFT)
    self.header_left_right.pack(fill="y", expand=True, side=ctk.LEFT)

    self.delete_user_top_prompt.pack(anchor="w", side=ctk.LEFT, padx=15, pady=10)
    self.delete_user_btn.pack(anchor="e", side=ctk.RIGHT, padx=(10, 20), pady=10)
    self.return_t_table_btn.pack(anchor="e", side=ctk.RIGHT, padx=(10, 10), pady=10)

    for widget in self.main_title_frame_left.winfo_children():
        widget.destroy()

    for widget in self.main_title_frame_right.winfo_children():
        widget.destroy()

    for widget in self.main_title_frame.winfo_children():
        widget.destroy()

    self.delete_icon = ctk.CTkImage(light_image=Image.open("Icons/edit-2-fill.png"),
                                  dark_image=Image.open("Icons/edit-2-fill.png"),
                                  size=(25, 25))

    self.delete_icon_holder = ctk.CTkLabel(self.main_title_frame, text="", image=self.delete_icon)
    self.delete_user_title = ctk.CTkLabel(self.main_title_frame, text="Delete User", text_color=w_f5, font=(fn_DSM, 20))

    # MAIN TITLE FRAME PACKING
    self.delete_icon_holder.pack(anchor="w", side=ctk.LEFT, padx=(10, 0))
    self.delete_user_title.pack(anchor="w", side=ctk.LEFT, padx=10)

    for widget in self.mg_user_table_frame.winfo_children():
        widget.destroy()

    self.user_delete_input_frame = ctk.CTkFrame(self.mg_user_table_frame, fg_color=metal_dark5, height=500)

    self.profile_name = ctk.CTkLabel( self.user_delete_input_frame , width=250, height=40,
                                      text=f"Do You Want To Delete {self.fullname} /  {self.username}",
                                         text_color=sgn_danger, font=(fn_DSM,24))

    self.profile_pic_frame = ctk.CTkFrame( self.user_delete_input_frame, width=250, height=200)
    self.user_image_holder = ctk.CTkLabel(self.profile_pic_frame, text="", corner_radius=10,
                                          text_color=w_f5, font=(fn_DSM, 12), fg_color=metal_dark1)

    self.user_delete_btn_frame = ctk.CTkFrame(self.mg_user_table_frame, height=40, fg_color=metal_dark5)
    self.user_delete_btn = ctk.CTkButton(self.user_delete_btn_frame, command=lambda:delete_users(user_id),
                                       height=40, width=200, text="Delete",font=(fn_DSM,14),
                                       fg_color=ash_c, hover_color=moonphasec)

    # MG USER EDIT INPUTS PACKING
    self.user_delete_input_frame.pack_propagate(False)
    self.user_delete_btn_frame.pack_propagate(False)

    self.user_delete_input_frame.pack(fill="both", expand=True)





    self.profile_pic_frame.pack_propagate(False)
    self.profile_pic_frame.pack(pady=(100, 10))
    self.user_image_holder.pack(fill="both", expand=True, pady=5, padx=5)

    self.profile_name.pack(pady=(20, 20))




    self.user_delete_btn_frame.pack(fill="both", expand=True, padx=10)
    self.user_delete_btn.pack(pady=20)


    def paste_users_data(self):

        def display_image_from_bytes(self, image_bytes):

            try:
                image = Image.open(io.BytesIO(image_bytes))
                image = image.resize((150, 150))

                user_image = ctk.CTkImage(light_image=image, dark_image=image, size=(150, 150))
                self.user_ctk_image = user_image

                self.user_image_holder.configure(image=user_image, text="")

                image_bytes = self.user_profile_pic

            except Exception as e:
                default_profile_image = ctk.CTkImage(light_image=Image.open("Images/Default_User_Profile.png"),
                                                     dark_image=Image.open("Images/Default_User_Profile.png"),
                                                     size=(150, 150))

                self.user_image_holder.configure(image=default_profile_image, font=(fn_DSM, 12), text_color=w_f5)

        # DISPLAY DATA

        display_image_from_bytes(self, image_bytes=self.user_profile_pic)

    paste_users_data(self)




















def show_users_table_a(self):

    for widget in self.manage_user_header_left.winfo_children():
        widget.destroy()


    for widget in self.main_title_frame.winfo_children():
        widget.destroy()

    main_content_width = 1166
    hd_nav = main_content_width / 2

    self.main_title_frame_left = ctk.CTkFrame(self.main_title_frame, width=hd_nav, fg_color=metal_dark5)

    self.mb_table_icon = ctk.CTkImage(light_image=Image.open("Icons/user-3-fill.png"),
                                      dark_image=Image.open("Icons/user-3-fill.png"),
                                      size=(25, 25))




    self.mb_table_icon_holder = ctk.CTkLabel(self.main_title_frame_left,text="",image=self.mb_table_icon)
    self.mg_table_title_text = ctk.CTkLabel(self.main_title_frame_left, text="Users Table", font=(fn_DSM, 20),
                                            text_color=w_f5)

    self.main_title_frame_right = ctk.CTkFrame(self.main_title_frame, width=hd_nav, fg_color=metal_dark5)


    self.switch_user_table_1 = ctk.CTkButton(self.main_title_frame_right,text="1",
                                             command=lambda:show_users_table_a(self),
                                             width=35, fg_color=ash_c, hover_color=moonphasec, border_width=1)

    self.switch_user_table_2 = ctk.CTkButton(self.main_title_frame_right, text="2",
                                             command=lambda: show_users_table_b(self),
                                             width=35, fg_color=metal_dark5, hover_color=moonphasec, border_width=1)




    # PACKING
    self.main_title_frame_left.pack_propagate(False)
    self.main_title_frame_right.pack_propagate(False)

    self.main_title_frame_left.pack(side=ctk.LEFT, fill="both")
    self.mb_table_icon_holder.pack(side=ctk.LEFT,padx=(10,0))
    self.mg_table_title_text.pack(side=ctk.LEFT,padx=(10, 0))
    self.main_title_frame_right.pack(side=ctk.LEFT, fill="both")

    self.switch_user_table_2.pack(side=ctk.RIGHT, anchor="e",padx=(5,20))
    self.switch_user_table_1.pack(side=ctk.RIGHT,anchor="e",padx=5)



    for widget in self.mg_user_table_frame.winfo_children():
        widget.destroy()

    self.users_table_header_a_frame = ctk.CTkFrame(self.mg_user_table_frame, height=50, fg_color=ash_c)
    self.users_scroll_table = ctk.CTkScrollableFrame(self.mg_user_table_frame,fg_color=metal_dark5,height=700)

    # PACKING
    self.users_table_header_a_frame.pack_propagate(False)
    self.users_table_header_a_frame.pack(fill="x", expand=True)
    self.users_scroll_table.pack(fill="both",expand=True)

    def truncate_text(text, max_length=15):
        if text is None:
            return ""
        text = str(text)
        return text if len(text) <= max_length else text[:max_length - 3] + "..."




    # SHOW USERS DATA ===== ===== ===== ===== ===== ===== ===== ===== ===== ===== ===== =====

    def show_users_data_a():

        # HEADER
        for widget in self.users_table_header_a_frame.winfo_children():
            widget.destroy()

        self.user_header_profile_pic = ctk.CTkButton(self.users_table_header_a_frame, text="Profile Picture", text_color=w_f5,
                                                   font=(fn_DSM, 15),fg_color=ash_c,hover_color=ash_c)
        self.user_header_fullname = ctk.CTkButton(self.users_table_header_a_frame, text="Full Name", text_color=w_f5,
                                            font=(fn_DSM, 15),fg_color=ash_c,hover_color=ash_c)
        self.user_header_email = ctk.CTkButton( self.users_table_header_a_frame, text="Email", text_color=w_f5, font=(fn_DSM, 15),
                                                fg_color=ash_c,hover_color=ash_c)
        self.user_header_username = ctk.CTkButton(self.users_table_header_a_frame, text="Username", text_color=w_f5,
                                                font=(fn_DSM, 15),fg_color=ash_c,hover_color=ash_c)
        self.user_header_status = ctk.CTkButton(self.users_table_header_a_frame, text="Status", text_color=w_f5, font=(fn_DSM, 15),
                                                fg_color=ash_c,hover_color=ash_c)
        self.user_header_role = ctk.CTkButton(self.users_table_header_a_frame, text="Role", text_color=w_f5,
                                              font=(fn_DSM, 15),
                                              fg_color=ash_c,hover_color=ash_c)
        self.user_header_action = ctk.CTkButton(self.users_table_header_a_frame, text="Action", text_color=w_f5, font=(fn_DSM, 15),
                                              fg_color=ash_c, width=200, hover_color=ash_c)



        self.users_table_header_a_frame.pack_propagate(False)
        self.users_table_header_a_frame.pack(fill="both", expand=True)

        self.user_header_profile_pic.pack(fill="both", side=ctk.LEFT, anchor="w")
        self.user_header_fullname.pack(fill="both", side=ctk.LEFT, anchor="w")
        self.user_header_email.pack(fill="both", side=ctk.LEFT, anchor="w", padx=(20,0))
        self.user_header_username.pack(fill="both", side=ctk.LEFT, anchor="w",padx=(25,0))
        self.user_header_status.pack(fill="both", side=ctk.LEFT, anchor="w",padx=(0))
        self.user_header_role.pack(fill="both", side=ctk.LEFT, anchor="w", padx=(0))
        self.user_header_action.pack(fill="both", side=ctk.LEFT, anchor="w", padx=(35, 0))


        # DATA
        for widget in self.users_scroll_table.winfo_children():
            widget.destroy()

        self.image_refs = []
        data = select_users()

        for row_index, row in enumerate(data, start=1):
            profile_pic_data = row[7]
            fullname = row[1]
            email = row[2]
            username = row[4]
            status = row[8]
            role = row[9]

            try:
                image = Image.open(io.BytesIO(profile_pic_data))
                image = image.resize((80, 80))
                photo = ImageTk.PhotoImage(image)
                self.image_refs.append(photo)

                image_label = tk.Label(self.users_scroll_table, image=photo)
                image_label.grid(row=row_index, column=0, padx=10, pady=5)

            except Exception as e:
                self.default_image = ctk.CTkImage(light_image=Image.open("Icons/user-3-fill.png"),
                                                  dark_image=Image.open("Icons/user-3-fill.png"),
                                                  size=(80, 80))
                image_label = ctk.CTkLabel(self.users_scroll_table,text="",image=self.default_image)
                image_label.grid(row=row_index, column=0, padx=10, pady=5)


            text_values = [fullname, email, username, status, role]

            for col_index, value in enumerate(text_values, start=1):

                cell_width = 170 if col_index == 1 else 80

                if col_index == 5 and value.strip().lower() == "admin":
                    hl_color = sgn_warning
                else:
                    hl_color = w_main_white

                lbl = ctk.CTkLabel(
                    self.users_scroll_table,
                    text=truncate_text(value, max_length=15),
                    text_color=hl_color,
                    font=(fn_DSM, 14),
                    width=cell_width,
                    height=40
                )

                lbl.grid(row=row_index, column=col_index, padx=25, pady=5)




                edit_btn = ctk.CTkButton(self.users_scroll_table, text="Edit", width=60,
                                         fg_color=sgn_warning, font=(fn_DSM, 13),
                                         text_color="white", hover_color="orange",
                                         command=lambda r=row: edit_users_action(self,r))

                delete_btn = ctk.CTkButton(self.users_scroll_table, text="Delete", width=60,
                                           fg_color=sgn_danger, font=(fn_DSM, 13),
                                           text_color="white", hover_color="red",
                                        command=lambda r=row: delete_users_action(self, r))

                edit_btn.grid(row=row_index, column=6, padx=(80, 0), pady=5, sticky="w")
                delete_btn.grid(row=row_index, column=6, padx=(150, 0), pady=5, sticky="w")

    show_users_data_a()



    # TABLE B USERS ===== ===== ===== ===== ===== ===== ===== ===== ===== ===== ===== ===== =====
    def show_users_table_b(self):

        for widget in self.main_title_frame.winfo_children():
            widget.destroy()

        main_content_width = 1166
        hd_nav = main_content_width / 2


        self.main_title_frame_left = ctk.CTkFrame(self.main_title_frame, width=hd_nav, fg_color=metal_dark5)

        self.mb_table_icon = ctk.CTkImage(light_image=Image.open("Icons/user-3-fill.png"),
                                          dark_image=Image.open("Icons/user-3-fill.png"),
                                          size=(25, 25))

        self.mb_table_icon_holder = ctk.CTkLabel(self.main_title_frame_left, text="", image=self.mb_table_icon)
        self.mg_table_title_text = ctk.CTkLabel(self.main_title_frame_left, text="Users Table", font=(fn_DSM, 20),
                                                text_color=w_f5)

        self.main_title_frame_right = ctk.CTkFrame(self.main_title_frame, width=hd_nav, fg_color=metal_dark5)

        self.switch_user_table_1 = ctk.CTkButton(self.main_title_frame_right, text="1",
                                                 command=lambda: show_users_table_a(self),
                                                 width=35, fg_color=metal_dark5, hover_color=moonphasec, border_width=1)
        self.switch_user_table_2 = ctk.CTkButton(self.main_title_frame_right, text="2",
                                                 command=lambda: show_users_table_b(self),
                                                 width=35, fg_color=ash_c, hover_color=moonphasec, border_width=1)



        # PACKING
        self.main_title_frame_left.pack_propagate(False)
        self.main_title_frame_right.pack_propagate(False)
        self.main_title_frame_left.pack(side=ctk.LEFT, fill="both")

        self.mb_table_icon_holder.pack(side=ctk.LEFT, padx=(10, 0))
        self.mg_table_title_text.pack(side=ctk.LEFT, padx=(10, 0))

        self.main_title_frame_right.pack(side=ctk.LEFT, fill="both")

        self.switch_user_table_2.pack(side=ctk.RIGHT, anchor="e", padx=(5, 20))
        self.switch_user_table_1.pack(side=ctk.RIGHT, anchor="e", padx=5)



        for widget in self.mg_user_table_frame.winfo_children():
            widget.destroy()

        self.users_table_header_a_frame = ctk.CTkFrame(self.mg_user_table_frame, height=50, fg_color=ash_c)
        self.users_scroll_table = ctk.CTkScrollableFrame(self.mg_user_table_frame, fg_color=metal_dark5, height=700)

        # PACKING
        self.users_table_header_a_frame.pack_propagate(False)
        self.users_table_header_a_frame.pack(fill="x", expand=True)
        self.users_scroll_table.pack(fill="both", expand=True)




        def show_users_data_b():
            # HEADER
            for widget in self.users_table_header_a_frame.winfo_children():
                widget.destroy()

            self.user_header_profile_pic = ctk.CTkButton(self.users_table_header_a_frame, text="Profile Picture",
                                                         text_color=w_f5,fg_color=ash_c,
                                                         font=(fn_DSM, 15),
                                                         hover_color=ash_c)
            self.user_header_fullname = ctk.CTkButton(self.users_table_header_a_frame, text="Full Name",
                                                      text_color=w_f5,fg_color=ash_c,
                                                      font=(fn_DSM, 15),
                                                      hover_color=ash_c)
            self.user_header_created_at = ctk.CTkButton(self.users_table_header_a_frame, text="Created_At", text_color=w_f5,
                                                   font=(fn_DSM, 15),fg_color=ash_c,
                                                   hover_color=ash_c)
            self.user_header_updated_at = ctk.CTkButton(self.users_table_header_a_frame, text="Updated_At", text_color=w_f5,
                                                      font=(fn_DSM, 15),fg_color=ash_c,
                                                      hover_color=ash_c)
    
            self.user_header_action = ctk.CTkButton(self.users_table_header_a_frame, text="Action", text_color=w_f5,
                                                    font=(fn_DSM, 15),fg_color=ash_c,
                                                    width=200, hover_color=ash_c)

            self.users_table_header_a_frame.pack_propagate(False)
            self.users_table_header_a_frame.pack(fill="both", expand=True)

            self.user_header_profile_pic.pack(fill="both", side=ctk.LEFT, anchor="w")
            self.user_header_fullname.pack(fill="both", side=ctk.LEFT, anchor="w")
            self.user_header_created_at.pack(fill="both", side=ctk.LEFT, anchor="w", padx=(0))
            self.user_header_updated_at.pack(fill="both", side=ctk.LEFT, anchor="w")
            self.user_header_action.pack(fill="both", side=ctk.LEFT, anchor="w", padx=(90, 0))



            # DATA
            for widget in self.users_scroll_table.winfo_children():
                widget.destroy()

            self.image_refs = []
            data = select_users()


            for row_index, row in enumerate(data, start=1):
                profile_pic_data = row[7]
                fullname = row[1]
                created_at = row[5]
                updated_at = row[6]

                try:
                    image = Image.open(io.BytesIO(profile_pic_data))
                    image = image.resize((80, 80))
                    photo = ImageTk.PhotoImage(image)
                    self.image_refs.append(photo)

                    image_label = tk.Label(self.users_scroll_table, image=photo)
                    image_label.grid(row=row_index, column=0, padx=10, pady=5)

                except Exception as e:
                    self.default_image = ctk.CTkImage(light_image=Image.open("Icons/user-3-fill.png"),
                                                      dark_image=Image.open("Icons/user-3-fill.png"),
                                                      size=(80, 80))

                    image_label = ctk.CTkLabel(self.users_scroll_table, text="", image=self.default_image)
                    image_label.grid(row=row_index, column=0, padx=10, pady=5)

                text_values = [fullname, created_at, updated_at]


                for col_index, value in enumerate(text_values, start=1):
                    cell_width = 170 if col_index == 1 else 80


                    lbl = ctk.CTkLabel(
                        self.users_scroll_table,
                        text=truncate_text(value, max_length=15),
                        text_color=w_main_white,
                        font=(fn_DSM, 14),
                        width=cell_width,
                        height=40
                    )

                    lbl.grid(row=row_index, column=col_index, padx=25, pady=5)


                    edit_btn = ctk.CTkButton(self.users_scroll_table, text="Edit", width=60,
                                             fg_color=sgn_warning, font=(fn_DSM, 13),
                                             text_color="white", hover_color="orange",
                                             command=lambda r=row: edit_users_action(self, r))

                    delete_btn = ctk.CTkButton(self.users_scroll_table, text="Delete", width=60,
                                               fg_color=sgn_danger, font=(fn_DSM, 13),
                                               text_color="white", hover_color="red",
                                               command=lambda r=row: delete_users_action(self, r))

                    edit_btn.grid(row=row_index, column=6, padx=(90, 0), pady=5, sticky="w")
                    delete_btn.grid(row=row_index, column=6, padx=(160, 0), pady=5, sticky="w")




        show_users_data_b()




















