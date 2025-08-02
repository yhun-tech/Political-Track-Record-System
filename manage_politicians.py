import customtkinter as ctk
from admin_contr import *
from manage_politicians_ux import *
from manage_users_contr import *
from manage_users_model import *

from database import *
from __init__ import *

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Politicians(ctk.CTkToplevel):
    def __init__(self, user_data,poli_id=None):
        super().__init__()


        # self.user_data = user_data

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

        self.poli_id = poli_id



        app_width = 1366
        app_height = 780

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = int((screen_width / 2) - (app_width / 2))
        y = int((screen_height / 2) - (app_height / 2))

        self.geometry(f"{app_width}x{app_height}+{x}+{y}")

        self.title("Manage Politicians")

        sidebar_width = 200
        main_content_width = 1166
        data_frame_width = 350
        header_height = 60


        def create_poli_widgets():

                self.poli_wrapper = ctk.CTkFrame(self,width=screen_width,height=screen_height,fg_color=plr_wbga)

                self.db_hero = ctk.CTkFrame(self.poli_wrapper, width=screen_width, height=screen_height,
                                            fg_color=metal_dark1, corner_radius=0)

                self.poli_sidebar = ctk.CTkFrame(self.db_hero, fg_color=metal_dark5,
                                            width=sidebar_width, height=screen_height, corner_radius=0)

                self.sb_logo_frame = ctk.CTkFrame( self.poli_sidebar , fg_color=metal_dark1, width=sidebar_width,
                                                  height=58)
                self.h_elect_logo_img = ctk.CTkImage(Image.open("Images/HEART ELECT FULL.png"), size=(100, 40))
                self.sb_logo_frame = ctk.CTkFrame(self.poli_sidebar, fg_color=metal_dark5, width=sidebar_width,
                                                  height=58)
                self.h_elect_logo = ctk.CTkLabel(self.sb_logo_frame, text="", image=self.h_elect_logo_img)


                self.sb_button_frame = ctk.CTkFrame(self.poli_sidebar , fg_color=metal_dark5)





                # Buttons with their respective commands
                self.sb_dashboard = ctk.CTkButton(self.sb_button_frame, text="Dashboard",
                                                  command=lambda:open_dashboard(self,user_data),
                                                  font=fnM1c, fg_color=metal_dark5, hover_color=moonphasec,
                                                  text_color=w_f5, width=sidebar_width)

                self.manage_politicians = ctk.CTkButton(self.sb_button_frame, text="Manage Politicians",
                                                        command=lambda: open_manage_politicians(self,user_data),
                                                        text_color=w_f5, hover_color=moonphasec,
                                                        font=fnM1c,  fg_color=ash_c, width=sidebar_width)

                self.manage_users = ctk.CTkButton(self.sb_button_frame, text="Manage Users",
                                                  command=lambda: open_manage_users(self,user_data),
                                                  font=(fn_DSM,14), fg_color=metal_dark5, text_color=w_f5,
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





                self.poli_content_frame = ctk.CTkFrame(self.db_hero,
                                                       width=main_content_width,height=screen_height,fg_color=metal_dark1)

                self.poli_header = ctk.CTkFrame(self.poli_content_frame,
                                                height=header_height,
                                                width=screen_width,
                                                fg_color=metal_dark1)

                hd_nav = main_content_width / 2
                hd_nav_left =  hd_nav
                hd_nav_right =  hd_nav


                self.poli_header_left = ctk.CTkFrame(self.poli_header,width=hd_nav_left,height=50,fg_color=metal_dark1)
                self.add_poli = ctk.CTkButton(self.poli_header_left,text="Add",command=lambda:show_add(self),
                                              text_color=metal_dark5,
                                              fg_color=plr_wbgb,hover_color=w_blue_white)

                self.poli_header_right = ctk.CTkFrame(self.poli_header, width=hd_nav_right, height=50,
                                                    fg_color=metal_dark5)

                self.admin_default_image = ctk.CTkImage(light_image=Image.open("Icons/user-3-fill.png")
                                                        , dark_image=Image.open("Icons/user-3-fill.png"),
                                                        size=(15, 15))

                self.admin_profile = ctk.CTkButton(self.poli_header_right, text="", image=self.admin_default_image,
                                                   command=lambda:toggle_edit_profile(self),
                                                   fg_color=metal_dark5, hover_color=ash_c,
                                                   border_width=1, corner_radius=10,
                                                   width=15, height=30)


                self.admin_header_info_frame = ctk.CTkFrame(self.poli_header_right, fg_color=metal_dark5, width=50)

                self.admin_username = ctk.CTkLabel(self.admin_header_info_frame, text=self.username, font=(fn_DSM, 14))
                self.admin_role = ctk.CTkLabel(self.admin_header_info_frame, text=self.role, font=(fn_DSM, 12),
                                               text_color=sgn_warning)

                self.admin_profile.pack(side=ctk.RIGHT, anchor="e", padx=(10, 30))
                self.admin_header_info_frame.pack(side=ctk.RIGHT, anchor="e", padx=(10), fill="y", expand=True)

                self.admin_username.pack(pady=(5, 0), padx=5, anchor="e")
                self.admin_role.pack(pady=(0, 5), padx=5, anchor="e")






                # MAIN INPUT DIV
                self.main_input_frame = ctk.CTkFrame(self.poli_content_frame,width=main_content_width,fg_color=metal_dark5)




                self.clicked_profile = False

                def toggle_edit_profile(self):

                    if self.clicked_profile:
                        self.clicked_profile = False
                        self.admin_profile.configure(fg_color=metal_dark5)
                        show_add(self)
                        print("UNCLICKED PROFILE")

                    else:

                        for widget in self.main_input_frame.winfo_children():
                            widget.destroy()

                        self.clicked_profile = True
                        self.admin_profile.configure(fg_color=ash_c)
                        show_edit_profile()
                        print("CLICKED PROFILE")


                def show_edit_profile():

                    # TITLE FRAME ===== ===== ===== ===== ===== ===== ===== ===== ===== ===== =====
                    self.poli_title_frame = ctk.CTkFrame(self.main_input_frame, height=50,fg_color=metal_dark5)
                    self.poli_title_frame_left = ctk.CTkFrame(self.poli_title_frame, height=50, fg_color=metal_dark5)
                    self.poli_title_frame_right = ctk.CTkFrame(self.poli_title_frame, height=50, fg_color=metal_dark5)



                    self.edit_profile_icon = ctk.CTkImage(light_image=Image.open("Icons/edit-2-fill.png"),
                                                          dark_image=Image.open("Icons/edit-2-fill.png"),
                                                          size=(25, 25))
                    self.edit_profile_frame_icon_holder = ctk.CTkLabel(self.poli_title_frame_left, text="",
                                                                       image=self.edit_profile_icon)
                    self.edit_profile_title_text = ctk.CTkLabel(self.poli_title_frame_left,
                                                                text="Edit Profile", text_color=w_f5, font=(fn_DSM, 20))

                    self.edit_profile_frame_icon_holder.pack(side=ctk.LEFT, anchor="w", padx=(10, 0), pady=10)
                    self.edit_profile_title_text.pack(side=ctk.LEFT, anchor="e", padx=10)





                    # PACKING
                    self.poli_title_frame.pack_propagate(False)
                    self.poli_title_frame_left.pack_propagate(False)
                    self.poli_title_frame_right.pack_propagate(False)

                    self.poli_title_frame.pack(fill="x", expand=True,anchor="n")
                    self.poli_title_frame_left.pack(side=ctk.LEFT, fill="both", expand=True)
                    self.poli_title_frame_right.pack(side=ctk.LEFT, fill="both", expand=True)








                    # EDIT INPUT  ===== ===== ===== ===== ===== ===== ===== ===== ===== ===== =====
                    self.edit_profile_frame = ctk.CTkFrame(self.main_input_frame, fg_color=metal_dark5,height=700,
                                                           corner_radius=0)

                    self.edit_input_frame = ctk.CTkFrame(self.edit_profile_frame,height=350, fg_color=metal_dark5)
                    self.edit_button_frame = ctk.CTkFrame(self.edit_profile_frame, height=50, fg_color=metal_dark5)
                    self.edit_pframe_left = ctk.CTkFrame(self.edit_input_frame, fg_color=metal_dark3)
                    self.edit_pframe_right = ctk.CTkFrame(self.edit_input_frame, fg_color=metal_dark3)





                    self.eye_close_icon = ctk.CTkImage(light_image=Image.open("Icons/eye-close-fill.png"),
                                                       dark_image=Image.open("Icons/eye-close-fill.png"),
                                                       size=(20, 20))
                    self.eye_open_icon = ctk.CTkImage(light_image=Image.open("Icons/eye-fill.png"),
                                                      dark_image=Image.open("Icons/eye-fill.png"),
                                                      size=(20, 20))
                    # INPUTS ===== ========== ===== ========== ===== ========== ===== ========== ===== ========== =====
                    # left <
                    self.profile_fullname = ctk.CTkEntry(self.edit_pframe_left, width=250, height=35,
                                                         fg_color=metal_dark3,
                                                         text_color=w_f5, font=(fn_DSM, 12),
                                                         placeholder_text="Fullname")
                    self.profile_username = ctk.CTkEntry(self.edit_pframe_left, width=250, height=35,
                                                         fg_color=metal_dark3,
                                                         text_color=w_f5, font=(fn_DSM, 12),
                                                         placeholder_text="Username")
                    self.profile_email = ctk.CTkEntry(self.edit_pframe_left, width=250, height=35, fg_color=metal_dark3,
                                                      text_color=w_f5, font=(fn_DSM, 12), placeholder_text="Email")
                    self.profile_password = ctk.CTkEntry(self.edit_pframe_left, width=250, height=35, show="•",
                                                         fg_color=metal_dark3,
                                                         text_color=w_f5, font=(fn_DSM, 12),
                                                         placeholder_text="Password")
                    self.my_pw_revealer = ctk.CTkButton(self.edit_pframe_left, command=lambda: toggle_pw_reveal(),
                                                        width=20, height=20, text="",
                                                        image=self.eye_close_icon,
                                                        fg_color=metal_dark1, border_color="grey")
                    self.my_pw_revealer.place(x=410, y=276)

                    self.pw_reveal = False
                    def toggle_pw_reveal():
                        if self.pw_reveal:
                            self.pw_reveal = False
                            self.my_pw_revealer.configure(image=self.eye_close_icon)
                            self.profile_password.configure(show="•")
                        else:
                            self.pw_reveal = True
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

                            # Load and display image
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
                    self.profile_pfp_pic_frame = ctk.CTkFrame(self.edit_pframe_right, width=250, height=200)
                    self.profile_pfp_holder = ctk.CTkLabel(self.profile_pfp_pic_frame, text="", fg_color=metal_dark3)
                    self.profile_choose_image_btn = ctk.CTkButton(self.edit_pframe_right, text="Select Image",
                                                                  command=lambda: select_image_and_store(self),
                                                                  font=(fn_DSM, 14), text_color=w_f5,
                                                                  width=250, height=30, fg_color=metal_dark4)

                    self.edit_update_btn = ctk.CTkButton(self.edit_button_frame, width=200, height=40, text="Update",
                                                         command=lambda: update_users(self),
                                                         fg_color=ash_c, hover_color=moonphasec, text_color=w_f5,
                                                         font=(fn_DSM, 14))


                    # PACKING ============================== ========================= ==================== ====================
                    self.edit_profile_frame.pack_propagate(False)
                    self.edit_profile_frame.pack(fill="both", expand=True,anchor="n")

                    self.edit_input_frame.pack_propagate(False)
                    self.edit_button_frame.pack_propagate(False)

                    self.edit_input_frame.pack(fill="both", expand=True)
                    self.edit_button_frame.pack(fill="x", expand=True)

                    self.edit_pframe_left.pack(fill="both", expand=True, side=ctk.LEFT, padx=(10, 5), pady=10)
                    self.edit_pframe_right.pack(fill="both", expand=True, side=ctk.LEFT, padx=(5, 10), pady=10)

                    self.profile_fullname.pack(pady=(50, 20))
                    self.profile_username.pack(pady=20)
                    self.profile_email.pack(pady=20)
                    self.profile_password.pack(pady=20)

                    self.profile_pfp_pic_frame.pack_propagate(False)
                    self.profile_pfp_pic_frame.pack(pady=(50, 10))
                    self.profile_pfp_holder.pack(fill="both", expand=True, pady=5, padx=5)
                    self.profile_choose_image_btn.pack(pady=20)

                    self.edit_update_btn.pack(pady=(5, 0))



                    #  PASTE DATA ON INPUTS
                    def paste_users_data(self):

                        def display_image_from_bytes(self, image_bytes, profile_set):

                            try:
                                image = Image.open(io.BytesIO(image_bytes))
                                image = image.resize((150, 150))

                                user_image = ctk.CTkImage(light_image=image, dark_image=image, size=(150, 150))
                                self.user_ctk_image = user_image

                                self.profile_pfp_holder.configure(image=user_image, text="")

                                image_bytes = self.user_profile_pic
                                profile_set = True



                            except Exception as e:
                                default_profile_image = ctk.CTkImage(
                                    light_image=Image.open("Images/Default_User_Profile.png"),
                                    dark_image=Image.open("Images/Default_User_Profile.png"),
                                    size=(150, 150))

                                self.profile_pfp_holder.configure(image=default_profile_image, font=(fn_DSM, 12),
                                                                  text="Upload Profile Picture", text_color=w_f5)

                        # DISPLAY DATA
                        self.profile_fullname.insert(0, self.fullname)
                        self.profile_username.insert(0, self.username)
                        self.profile_email.insert(0, self.email)
                        self.profile_password.insert(0, self.password)
                        display_image_from_bytes(self, image_bytes=self.user_profile_pic, profile_set=True)

                    paste_users_data(self)







                def set_admin_pfp(self, image_bytes):

                    try:
                        admin_image = Image.open(io.BytesIO(image_bytes))
                        admin_image = admin_image.resize((30, 30))

                        admin_pfp_image = ctk.CTkImage(light_image=admin_image, dark_image=admin_image,
                                                       size=(20, 20))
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




                # PACKING ============================ =========================== ==========================
                self.poli_wrapper.grid_propagate(False)
                self.poli_wrapper.pack()

                self.db_hero.grid_propagate(False)
                self.db_hero.pack(fill="both",expand=True)

                self.poli_sidebar.pack_propagate(False)
                self.poli_sidebar.grid(row=0,column=1,padx=(0,5))

                self.sb_logo_frame.pack_propagate(False)
                self.sb_logo_frame.pack(pady=(0, 5), padx=10)
                self.h_elect_logo.pack(pady=10)

                self.sb_button_frame.pack(pady=20, padx=5)


                self.sb_dashboard.pack(pady=10, padx=5)
                self.manage_politicians.pack(pady=10, padx=5)
                self.manage_users.pack(pady=10, padx=5)
                self.logout.pack(pady=10, padx=5)


                self.poli_content_frame.pack_propagate(False)
                self.poli_content_frame.grid(row=0,column=2,padx=(5,0))

                # HEADER
                self.poli_header.pack_propagate(False)
                self.poli_header.pack(pady=(0,5))

                self.poli_header_left.grid_propagate(False)
                self.poli_header_right.pack_propagate(False)
                self.poli_header_left.pack(side=ctk.LEFT,fill="both",expand=True)
                self.add_poli.grid(row=0,column=1,padx=25,pady=10)

                self.poli_header_right.pack(side=ctk.LEFT,fill="x")




                # MAIN POLI INPUT FRAME
                self.main_input_frame.pack_propagate(False)
                self.main_input_frame.pack(pady=(0,5),fill="both",expand=True)




                show_add(self)



        create_poli_widgets()

