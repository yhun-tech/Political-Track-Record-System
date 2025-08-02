import os
from __init__ import *
import customtkinter as ctk
from PIL import Image
import io
from tkinter import filedialog

from manage_politicians_model import *
from manage_user_hearts_model import *
from manage_users_model import *
from feed_helper import *
from admin_contr import *



class Feed(ctk.CTkToplevel):
    def __init__(self,user_data):
        super().__init__()


        # USERS DATA
        self.user_id = user_data[0]
        self.user_fullname = user_data[1]
        self.user_email = user_data[2]
        self.user_password = user_data[3]
        self.user_username = user_data[4]
        self.user_created_at = user_data[5]
        self.user_updated_at = user_data[6]
        self.user_profile_pic = user_data[7]
        self.user_status = user_data[8]
        self.user_role = user_data[9]


        published_poli_data = select_published_politician()

        self.title("Feed")

        app_width = 1366
        app_height = 780

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = int((screen_width / 2) - (app_width / 2))
        y = int((screen_height / 2) - (app_height / 2))


        self.geometry(f"{app_width}x{app_height}+{x}+{y}")

        sidebar_width = 200
        main_content_width = 1166
        header_height = 60



        def create_feed_widgets():


            self.feed_wrapper = ctk.CTkFrame(self, width=screen_width, height=screen_height, fg_color=metal_dark1)

            self.db_hero = ctk.CTkFrame(self.feed_wrapper, width=screen_width, height=screen_height,
                                        fg_color=metal_dark1,corner_radius=0)

            self.feed_sidebar = ctk.CTkFrame(  self.feed_wrapper, fg_color=metal_dark5,
                                             width=sidebar_width, height=screen_height, corner_radius=0)

            self.h_elect_logo_img = ctk.CTkImage(Image.open("Images/HEART ELECT FULL.png"), size=(100, 40))
            self.sb_logo_frame = ctk.CTkFrame(self.feed_sidebar, fg_color=metal_dark5, width=sidebar_width, height=58)
            self.h_elect_logo = ctk.CTkLabel(self.sb_logo_frame, text="", image=self.h_elect_logo_img)

            self.sb_button_frame = ctk.CTkFrame(self.feed_sidebar, fg_color=metal_dark5)




            # BUTTONS
            self.user_feed = ctk.CTkButton(self.sb_button_frame, text="Feed",command=lambda:load_feed_w_poli(self,published_poli_data),
                                              font=fnM1c, fg_color=ash_c, hover_color=moonphasec,
                                              text_color=w_f5, width=sidebar_width)
            self.user_hearts = ctk.CTkButton(self.sb_button_frame, text="Hearts",command=lambda:show_poli_hearts(self),
                                                    text_color=w_f5, hover_color=moonphasec,
                                                    font=fnM1c, fg_color=metal_dark5, width=sidebar_width)
            self.logout = ctk.CTkButton(self.sb_button_frame, text="Logout",command=lambda:exit_workplace(self),
                                             text_color=w_f5, hover_color=moonphasec,
                                             font=fnM1c, fg_color=metal_dark5, width=sidebar_width)
            self.feed_header = ctk.CTkFrame(self.db_hero,
                                            height=header_height,
                                            width=screen_width,
                                            fg_color=metal_dark1)

            self.feed_content_frame = ctk.CTkFrame(self.db_hero,
                                                   width=main_content_width, height=screen_height, fg_color=metal_dark5)

            hd_nav = main_content_width / 2
            self.feed_header_left = ctk.CTkFrame(self.feed_header,width=hd_nav, height=50, fg_color=metal_dark1)
            self.header_left_position_title = ctk.CTkLabel(self.feed_header_left,text=f"All Politicians",
                                                           text_color=w_f5,font=(fn_DSM,20))



            self.feed_header_right = ctk.CTkFrame(self.feed_header, width=hd_nav, height=50,
                                                  fg_color=metal_dark5)
            self.admin_default_image = ctk.CTkImage(light_image=Image.open("Icons/user-3-fill.png")
                                                    , dark_image=Image.open("Icons/user-3-fill.png"),
                                                    size=(15, 15))
            
            self.admin_profile = ctk.CTkButton(  self.feed_header_right, text="",
                                               command=lambda:toggle_edit_profile(self),
                                               fg_color=metal_dark5, hover_color=ash_c,
                                               border_width=1, corner_radius=10,
                                               width=15, height=30)

            self.admin_header_info_frame = ctk.CTkFrame(self.feed_header_right, fg_color=metal_dark5, width=50)

            self.admin_username = ctk.CTkLabel(self.admin_header_info_frame, text=  self.user_username , font=(fn_DSM, 14))
            self.admin_role = ctk.CTkLabel(self.admin_header_info_frame, text=self.user_role, font=(fn_DSM, 12),
                                           text_color=sgn_warning)

            self.admin_profile.pack(side=ctk.RIGHT, anchor="e", padx=(10, 30))
            self.admin_header_info_frame.pack(side=ctk.RIGHT, anchor="e", padx=(10), fill="y", expand=True)

            self.admin_username.pack(pady=(5, 0), padx=5, anchor="e")
            self.admin_role.pack(pady=(0, 5), padx=5, anchor="e")
            self.username = ctk.CTkLabel(self.feed_header_right,text= self.user_username,text_color=w_f5,font=(fn_DSM,14))


            all_positions = ["All",
                             "President", "Vice President", "Senator",
                             "District Representative","Party List Representative",
                             "Governor", "Vice Governor", "Provincial Board Member",
                             "Mayor", "Vice Mayor", "City Councilor",
                             "Barangay Captain", "Barangay Councilor",
                             "SK Chairperson", "SK Councilor"]



            def show_selection(self):

                selected_posi = self.all_cmb.get()


                if selected_posi == "All":
                    self.header_left_position_title.configure(text="All Politicians", fg_color=metal_dark1,
                                                              text_color=w_f5)
                    load_feed_w_poli(self, published_poli_data)

                elif selected_posi == "Sort By Positions":
                    self.header_left_position_title.configure(text="All Politicians", fg_color=metal_dark1,
                                                              text_color=w_f5)
                    load_feed_w_poli(self, published_poli_data)

                elif selected_posi == "President":
                    self.header_left_position_title.configure(text="President", fg_color=president_color,
                                                              corner_radius=8, text_color=metal_dark5)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Vice President":
                    self.header_left_position_title.configure(text="Vice President", fg_color=vice_president_color,
                                                              corner_radius=8, text_color=metal_dark5)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Senator":
                    self.header_left_position_title.configure(text="Senator", fg_color=senator_color, text_color=w_f5,
                                                              corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "District Representative":
                    self.header_left_position_title.configure(text="District Representative",
                                                              fg_color=district_representative_color, text_color=w_f5,
                                                              corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Party List Representative":
                    self.header_left_position_title.configure(text="Party List Representative",
                                                              fg_color=party_list_representative_color, text_color=w_f5,
                                                              corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Governor":
                    self.header_left_position_title.configure(text="Governor", fg_color=governor_color, text_color=w_f5,
                                                              corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Vice Governor":
                    self.header_left_position_title.configure(text="Vice Governor", fg_color=vice_governor_color,
                                                              text_color=w_f5, corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Provincial Board Member":
                    self.header_left_position_title.configure(text="Provincial Board Member",
                                                              fg_color=provincial_board_member_color, text_color=w_f5,
                                                              corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Mayor":
                    self.header_left_position_title.configure(text="Mayor", fg_color=mayor_color, text_color=w_f5,
                                                              corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Vice Mayor":
                    self.header_left_position_title.configure(text="Vice Mayor", fg_color=vice_mayor_color,
                                                              text_color=w_f5, corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "City Councilor":
                    self.header_left_position_title.configure(text="City Councilor", fg_color=city_councilor_color,
                                                              text_color=w_f5, corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Barangay Captain":
                    self.header_left_position_title.configure(text="Barangay Captain", fg_color=barangay_captain_color,
                                                              text_color=w_f5, corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "Barangay Councilor":
                    self.header_left_position_title.configure(text="Barangay Councilor",
                                                              fg_color=barangay_councilor_color, text_color=w_f5,
                                                              corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "SK Chairperson":
                    self.header_left_position_title.configure(text="SK Chairperson", fg_color=sk_chairperson_color,
                                                              text_color=w_f5, corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))

                elif selected_posi == "SK Councilor":
                    self.header_left_position_title.configure(text="SK Councilor", fg_color=sk_councilor_color,
                                                              text_color=w_f5, corner_radius=8)
                    load_feed_w_poli(self, filter_poli(selected_posi))


                else:
                    load_feed_w_poli(self, filter_poli(selected_posi))


                self.all_cmb.set(selected_posi)


            def create_filter(self):

                self.all_cmb = ctk.CTkComboBox(self.feed_input_title_frame_right,width=200,height=30,
                                               values=all_positions,font=(fn_DSM,12),
                                               fg_color=metal_dark5,)
                self.all_cmb.set("Sort By Positions")
                self.submit_filter = ctk.CTkButton(self.feed_input_title_frame_right, text="Submit",
                                                   command=lambda: show_selection(self),fg_color=plr_bluea,
                                                   text_color=w_f5, font=(fn_DSM, 12), width=50)

                self.submit_filter.pack(side=ctk.RIGHT, anchor="e", padx=(5, 20), pady=5)
                self.all_cmb.pack(side=ctk.RIGHT, anchor="e", padx=(5, 10), pady=5)







            # MAIN INPUT DIV
            self.main_input_div =  ctk.CTkFrame(self.feed_content_frame,fg_color=metal_dark1)

            self.feed_input_title_frame = ctk.CTkFrame(self.main_input_div, height=50, fg_color=metal_dark5)
            self.feed_input_title_frame_left = ctk.CTkFrame(self.feed_input_title_frame, height=50,
                                                            width=hd_nav,fg_color=metal_dark5)

            self.feed_input_title_icon_img = ctk.CTkImage(dark_image=Image.open("Icons/heart-fill.png"),
                                                      light_image=Image.open("Icons/heart-fill.png"),
                                                      size=(25, 25))

            self.feed_input_title_icon = ctk.CTkLabel(self.feed_input_title_frame_left,text=""
                                                      )
            self.feed_input_title = ctk.CTkLabel(self.feed_input_title_frame_left,
                                                 text="Heart Your Politicians",
                                                 text_color=w_f5,
                                                 font=(fn_DSM, 20))
            self.feed_input_title_frame_right = ctk.CTkFrame(self.feed_input_title_frame, height=50,
                                                             width=hd_nav,fg_color=metal_dark5)
            self.feed_main_scroll = ctk.CTkScrollableFrame(self.main_input_div, height=700, fg_color=metal_dark1)








































            def show_poli_hearts(self):



                for widget in self.sb_button_frame.winfo_children():
                    widget.destroy()

                self.user_feed = ctk.CTkButton(self.sb_button_frame, text="Feed",
                                               command=lambda: load_feed_w_poli(self,published_poli_data),
                                               font=fnM1c, fg_color=metal_dark5, hover_color=moonphasec,
                                               text_color=w_f5, width=sidebar_width)

                self.user_hearts = ctk.CTkButton(self.sb_button_frame, text="Hearts",
                                                 command=lambda: show_poli_hearts(self),
                                                 text_color=w_f5, hover_color=moonphasec,
                                                 font=fnM1c, fg_color=ash_c, width=sidebar_width)

                self.logout = ctk.CTkButton(self.sb_button_frame, text="Logout", command=lambda: exit_workplace(self),
                                            text_color=w_f5, hover_color=moonphasec,
                                            font=fnM1c, fg_color=metal_dark5, width=sidebar_width)

                self.user_feed.pack(pady=10, padx=10)
                self.user_hearts.pack(pady=10, padx=10)
                self.logout.pack(pady=10, padx=10)

                for widget in self.feed_input_title_frame_left.winfo_children():
                    widget.destroy()

                self.feed_input_title_icon_img = ctk.CTkImage(dark_image=Image.open("Icons/heart-fill.png"),
                                                              light_image=Image.open("Icons/heart-fill.png"),
                                                              size=(35, 35))
                self.feed_input_title_icon = ctk.CTkLabel(self.feed_input_title_frame_left, text=""
                                                          , image=self.feed_input_title_icon_img)

                self.feed_input_title = ctk.CTkLabel(self.feed_input_title_frame_left,
                                                     text="Favorite Politicians",
                                                     text_color=w_f5,
                                                     font=(fn_DSM, 20))

                self.feed_input_title_icon.pack(side=ctk.LEFT, anchor="w", padx=(10, 5))
                self.feed_input_title.pack(anchor="w", pady=10, padx=(5, 20))



                for widget in self.feed_input_title_frame_right.winfo_children():
                    widget.destroy()

                create_filter(self)

                for widget in self.feed_main_scroll.winfo_children():
                    widget.destroy()

                hearted_polis = select_user_hearts(user_id=self.user_id)

                for poli_data in hearted_polis:
                    create_heart_poli_card(self,poli_data)


            def create_heart_poli_card(self,poli_data):

                user_id = user_data[0]
                poli_data_id = poli_data[0]
                poli_data_fullname = poli_data[1]
                poli_data_position = poli_data[3]
                poli_data_profile_image = poli_data[8]
                poli_data_date_hearted = poli_data[21]


                self.user_hearts_card = ctk.CTkFrame(self.feed_main_scroll,fg_color=metal_dark5,height=300)
                self.user_hearts_card_left = ctk.CTkFrame(self.user_hearts_card,fg_color=metal_dark1,width=300)
                self.uh_poli_profile_holder = ctk.CTkLabel(self.user_hearts_card_left, text="")

                self.user_hearts_card_mid = ctk.CTkFrame(self.user_hearts_card, fg_color=metal_dark1)
                self.uh_card_right_fname = ctk.CTkFrame(self.user_hearts_card_mid,fg_color=metal_dark1,height=100)
                self.poli_fullname_txt = ctk.CTkLabel( self.uh_card_right_fname,text=f"{poli_data_fullname}"
                                                      ,text_color=w_f5,font=(fn_DSM, 24))

                self.uh_card_right_position = ctk.CTkFrame(self.user_hearts_card_mid,fg_color=metal_dark1,height=100)
                self.poli_position_lbl = ctk.CTkLabel( self.uh_card_right_position, text="POSITION:"
                                                      , text_color="grey", font=(fn_DSM, 14))
                self.poli_position_txt = ctk.CTkLabel( self.uh_card_right_position, text=f"{poli_data_position}"
                                                      , text_color=w_f5, font=(fn_DSM, 14))

                self.uh_card_right_date_created = ctk.CTkFrame(self.user_hearts_card_mid,fg_color=metal_dark1,height=100)
                self.poli_date_created_lbl = ctk.CTkLabel(   self.uh_card_right_date_created, text="HEARTED ON: "
                                                      , text_color="grey", font=(fn_DSM, 14))
                self.poli_date_created_txt = ctk.CTkLabel(self.uh_card_right_date_created, text=f"{poli_data_date_hearted}"
                                                      ,text_color=w_f5, font=(fn_DSM, 14))


                self.user_hearts_card_right = ctk.CTkFrame(self.user_hearts_card, fg_color=metal_dark5,width=100)


                self.feed_input_title_icon_img = ctk.CTkImage(dark_image=Image.open("Icons/heart-fill.png"),
                                                              light_image=Image.open("Icons/heart-fill.png"),
                                                              size=(45, 45))
                self.feed_input_title_icon_img_line = ctk.CTkImage(dark_image=Image.open("Icons/heart-line.png"),
                                                              light_image=Image.open("Icons/heart-line.png"),
                                                              size=(45, 45))

                self.feed_input_title_icon = ctk.CTkButton(self.user_hearts_card_right,text="",
                                  command=lambda:unheart_politicians_list(user_id, poli_data_id,self.feed_input_title_icon),
                                  fg_color=metal_dark5,hover_color=moonphasec,
                                  image=self.feed_input_title_icon_img)






                def set_poli_pfp(self, image_bytes):

                    try:
                        poli_image = Image.open(io.BytesIO(image_bytes))
                        poli_image = poli_image.resize((250, 250))

                        poli_pfp_image = ctk.CTkImage(light_image=poli_image, dark_image=poli_image,
                                                      size=(250, 250))
                        self.poli_ctk_image = poli_pfp_image

                        self.uh_poli_profile_holder.configure(image=poli_pfp_image, text="")
                        self.uh_poli_profile_holder.pack(fill="both", expand=True, pady=10, padx=10)
                        image_bytes = poli_data_profile_image


                    except Exception as e:

                        self.poli_profile = ctk.CTkImage(
                            light_image=Image.open("Images/Default_User_Profile.png"),
                            dark_image=Image.open("Images/Default_User_Profile.png"),
                            size=(20, 20))

                        self.uh_poli_profile_holder.configure(image=poli_data_profile_image, text="")

                set_poli_pfp(self, image_bytes=poli_data_profile_image)










                # PACKING ======  ====== ====== ====== ====== ====== ====== ====== ====== ====== ======
                self.user_hearts_card.pack_propagate(False)
                self.user_hearts_card.pack(fill="both",expand=True,pady=10,padx=0)

                self.user_hearts_card_left.pack_propagate(False)
                self.user_hearts_card_mid.pack_propagate(False)
                self.user_hearts_card_right.pack_propagate(False)

                self.user_hearts_card_left.pack(side=ctk.LEFT,fill="both",pady=10,padx=(10,5))
                self.uh_poli_profile_holder.pack(fill="both",expand=True,pady=10,padx=10)



                self.user_hearts_card_mid.pack(side=ctk.LEFT, fill="both", pady=10, padx=5,expand=True)

                self.uh_card_right_fname.pack_propagate(False)
                self.uh_card_right_position.pack_propagate(False)
                self.uh_card_right_date_created.pack_propagate(False)


                self.uh_card_right_fname.pack(fill="x",expand=True)
                self.poli_fullname_txt.pack(anchor="nw",pady=10,padx=10)


                self.uh_card_right_position.pack(fill="x",expand=True)
                self.poli_position_lbl.pack(anchor="nw", side=ctk.LEFT, pady=10, padx=(10,5))
                self.poli_position_txt.pack(anchor="nw", side=ctk.LEFT, pady=10, padx=(0,5))


                self.uh_card_right_date_created.pack(fill="x",expand=True)
                self.poli_date_created_lbl.pack(anchor="nw",side=ctk.LEFT,pady=10, padx=(10,5))
                self.poli_date_created_txt.pack(anchor="nw",side=ctk.LEFT,pady=10, padx=(0,5))



                self.user_hearts_card_right.pack(side=ctk.LEFT, fill="both", pady=10, padx=(5,10))
                self.feed_input_title_icon.pack(anchor="sw",padx=10,pady=10)






            def load_feed_w_poli(self,poli_data_list,from_feed=False):

                if from_feed:
                    self.header_left_position_title.configure(
                        text="All Politicians",
                        fg_color=metal_dark1,
                        text_color=w_f5
                    )
                


                for widget in self.sb_button_frame.winfo_children():
                    widget.destroy()

                self.user_feed = ctk.CTkButton(self.sb_button_frame, text="Feed",
                                               command=lambda: load_feed_w_poli(self,published_poli_data,from_feed=True),
                                               font=fnM1c, fg_color=ash_c, hover_color=moonphasec,
                                               text_color=w_f5, width=sidebar_width)

                self.user_hearts = ctk.CTkButton(self.sb_button_frame, text="Hearts",
                                                 command=lambda: show_poli_hearts(self),
                                                 text_color=w_f5, hover_color=moonphasec,
                                                 font=fnM1c, fg_color=metal_dark5, width=sidebar_width)

                self.logout = ctk.CTkButton(self.sb_button_frame, text="Logout",command=lambda: exit_workplace(self),
                                            text_color=w_f5, hover_color=moonphasec,
                                            font=fnM1c, fg_color=metal_dark5, width=sidebar_width)
                self.user_feed.pack(pady=10, padx=10)
                self.user_hearts.pack(pady=10, padx=10)
                self.logout.pack(pady=10, padx=10)


                for widget in self.feed_input_title_frame_left.winfo_children():
                    widget.destroy()

                self.feed_input_title_icon_img = ctk.CTkImage(dark_image=Image.open("Icons/heart-add-fill.png"),
                                                              light_image=Image.open("Icons/heart-add-fill.png"),
                                                              size=(35, 35))
                self.feed_input_title_icon = ctk.CTkLabel(self.feed_input_title_frame_left, text=""
                                                          , image=self.feed_input_title_icon_img)

                self.feed_input_title = ctk.CTkLabel(self.feed_input_title_frame_left,
                                                     text="Heart Your Politicians",
                                                     text_color=w_f5,
                                                     font=(fn_DSM, 20))

                self.feed_input_title_icon.pack(side=ctk.LEFT, anchor="w", padx=(10, 5))
                self.feed_input_title.pack(side=ctk.LEFT,anchor="w", pady=10, padx=(5, 20))

                for widget in self.feed_input_title_frame_right.winfo_children():
                    widget.destroy()

                create_filter(self)



                for widget in self.feed_main_scroll.winfo_children():
                    widget.destroy()

                for poli_data in poli_data_list:
                    create_poli_card(self,poli_data)


            def create_poli_card(self,poli_data):



                poli_data_id = poli_data[0]
                poli_data_fullname = poli_data[1]
                poli_data_party = poli_data[2]
                poli_data_position = poli_data[3]
                poli_data_state = poli_data[4]
                poli_data_term_start = poli_data[5]
                poli_data_term_end = poli_data[6]
                poli_data_exp_years = poli_data[7]
                poli_data_profile_image = poli_data[8]
                poli_data_website = poli_data[9]
                poli_data_email = poli_data[10]
                poli_data_social_media = poli_data[11]
                poli_data_biography = poli_data[12]
                poli_data_stances = poli_data[14]
                poli_data_age = poli_data[16]
                poli_data_birthdate = poli_data[17]
                poli_data_birthplace = poli_data[18]
                poli_data_education = poli_data[19]
                poli_data_achievement = poli_data[20]


                # USERS DATA
                user_id = user_data[0]

                self.card = ctk.CTkFrame(self.feed_main_scroll, fg_color=metal_dark1, corner_radius=15)

                # Subframes inside card
                self.poli_temp_header = ctk.CTkFrame(self.card, fg_color=ash_c, height=50)
                self.poli_temp_main_data = ctk.CTkFrame(self.card, fg_color=metal_dark5, height=180)
                self.poli_temp_poli_bg = ctk.CTkFrame(self.card, fg_color=metal_dark5, height=270)
                self.poli_temp_poli_agenda = ctk.CTkFrame(self.card, fg_color=metal_dark5, height=100)

                # HEADER
                self.profile_header = ctk.CTkFrame(self.poli_temp_main_data, height=180, width=200, fg_color=ash_c,
                                                       corner_radius=15)
                self.profile_header_holder = ctk.CTkLabel(self.profile_header, text="", image="")


                # MAIN DATA
                self.data_a_frame = ctk.CTkFrame(self.poli_temp_main_data, fg_color=metal_dark5)


                def set_poli_pfp(self, image_bytes):

                    try:
                        poli_image = Image.open(io.BytesIO(image_bytes))
                        poli_image = poli_image.resize((150, 150))

                        poli_pfp_image = ctk.CTkImage(light_image=poli_image, dark_image=poli_image,
                                                          size=(150, 150))
                        self.poli_ctk_image = poli_pfp_image

                        self.profile_header_holder.configure(image=poli_pfp_image, text="")
                        self.profile_header_holder.pack(fill="both", expand=True, pady=10, padx=10)

                        image_bytes = poli_data_profile_image

                    except Exception as e:

                        self.poli_profile = ctk.CTkImage(
                            light_image=Image.open("Images/Default_User_Profile.png"),
                            dark_image=Image.open("Images/Default_User_Profile.png"),
                            size=(20, 20))

                        self.profile_header_holder.configure(image=poli_data_profile_image, text="")

                set_poli_pfp(self, image_bytes=poli_data_profile_image)




                self.data_a_left_frame = ctk.CTkFrame(self.data_a_frame, fg_color=metal_dark1)
                self.poli_fullname = ctk.CTkLabel(self.data_a_left_frame,
                                                      text=f"{truncate_text(poli_data_fullname)}",
                                                      font=(fn_DSM, 24)
                                                      , text_color=w_pure_white)

                self.data_a_left_frame_b = ctk.CTkFrame(self.data_a_left_frame, fg_color=metal_dark1, height=200)
                self.data_a_left_frame_b_age = ctk.CTkFrame(self.data_a_left_frame_b, fg_color=metal_dark1,
                                                                height=60)
                self.data_a_left_frame_b_bdate = ctk.CTkFrame(self.data_a_left_frame_b, fg_color=metal_dark1,
                                                                  height=100)

                self.poli_age_lbl = ctk.CTkLabel(self.data_a_left_frame_b_age, text="AGE:", font=(fn_DSM, 14)
                                                     , text_color="grey")
                self.poli_age = ctk.CTkLabel(self.data_a_left_frame_b_age, text=f"{poli_data_age}",
                                                 font=(fn_DSM, 14)
                                                 , text_color=w_f5)
                self.poli_data_birthdate_lbl = ctk.CTkLabel(self.data_a_left_frame_b_bdate, text="BIRTHDATE: ",
                                                                font=(fn_DSM, 14)
                                                                , text_color="grey")
                self.poli_data_birthdate = ctk.CTkLabel(self.data_a_left_frame_b_bdate,
                                                            text=f"{poli_data_birthdate}", font=(fn_DSM, 14)
                                                            , text_color=w_f5)

                # right
                self.data_a_right_frame = ctk.CTkFrame(self.data_a_frame, fg_color=metal_dark1)
                self.data_a_right_frame_bp = ctk.CTkFrame(self.data_a_right_frame, fg_color=metal_dark1, height=90)
                self.data_a_right_frame_exp_y = ctk.CTkFrame(self.data_a_right_frame, fg_color=metal_dark1,
                                                                 height=150)

                self.poli_data_birthplace_lbl = ctk.CTkLabel(self.data_a_right_frame_bp, text="BIRTHPLACE: ",
                                                                 font=(fn_DSM, 14)
                                                                 , text_color="grey")
                self.poli_data_birthplace = ctk.CTkLabel(self.data_a_right_frame_bp,
                                                             text=f"{poli_data_birthplace}",
                                                             font=(fn_DSM, 14)
                                                             , text_color=w_f5)
                self.poli_data_exp_years_lbl = ctk.CTkLabel(self.data_a_right_frame_exp_y,
                                                                text="YEARS OF SERVICES: ",
                                                                font=(fn_DSM, 14)
                                                                , text_color="grey")
                self.poli_data_exp_years = ctk.CTkLabel(self.data_a_right_frame_exp_y,
                                                            text=f"{poli_data_exp_years}",
                                                            font=(fn_DSM, 14)
                                                            , text_color=w_f5)



                # EDUCATION
                self.educ_bg_frame = ctk.CTkFrame(self.poli_temp_poli_bg, fg_color=metal_dark5, width=450)
                self.educ_x_bio_frame = ctk.CTkFrame(self.educ_bg_frame, fg_color=metal_dark5)

                self.educ_cat_frame = ctk.CTkButton(self.educ_bg_frame, text="Educational Background",
                                                        text_color=w_f5, font=(fn_DSM, 16),
                                                        fg_color=ash_b, hover_color=moonphasec)
                self.educ_data_frame = ctk.CTkFrame(self.educ_x_bio_frame, fg_color=metal_dark1, height=100)
                self.educ_data_sframe = ctk.CTkScrollableFrame(self.educ_data_frame, fg_color=metal_dark1,orientation="horizontal",
                                                                   height=200, scrollbar_button_hover_color=metal_dark5,
                                                                   scrollbar_button_color=metal_dark1)

                self.poli_data_education_text = ctk.CTkLabel(self.educ_data_sframe,
                                                                 text=f"{poli_data_education}", text_color=w_f5,
                                                                 font=(fn_DSM, 14))

                # BIOGRAPHY
                self.biography_data_frame = ctk.CTkFrame(self.educ_x_bio_frame, fg_color=metal_dark1, height=200)
                self.biography_data_frame_lbl = ctk.CTkLabel(self.biography_data_frame, text="BIOGRAPHY",
                                                                 text_color="grey",
                                                                 font=(fn_DSM, 14))
                self.biography_data_sframe = ctk.CTkScrollableFrame(self.biography_data_frame, fg_color=metal_dark1,
                                                                        height=200,orientation="horizontal",
                                                                        scrollbar_button_hover_color=metal_dark5,
                                                                        scrollbar_button_color=metal_dark1)
                self.poli_data_biography_text = ctk.CTkLabel(self.biography_data_sframe,
                                                                 text=f"{poli_data_biography}", text_color=w_f5,
                                                                 font=(fn_DSM, 14))

                # AFFILIATION / CONTACTS
                self.affil_contact_bg_frame = ctk.CTkFrame(self.poli_temp_poli_bg, fg_color=metal_dark5)

                self.afill_frame = ctk.CTkFrame(self.affil_contact_bg_frame, fg_color=metal_dark5)
                self.poli_affil_cat_frame = ctk.CTkButton(self.afill_frame, text="Political Affiliation",
                                                              text_color=w_f5, font=(fn_DSM, 16),
                                                              fg_color=ash_b, hover_color=moonphasec)
                self.affil_data_sframe = ctk.CTkScrollableFrame(self.afill_frame,
                                                                    fg_color=metal_dark1,
                                                                    scrollbar_button_color=metal_dark1,
                                                                    scrollbar_button_hover_color=metal_dark1)
                self.afill_data_party_frame = ctk.CTkFrame(self.affil_data_sframe, fg_color=metal_dark1, height=75)
                self.poli_data_party_lbl = ctk.CTkLabel(self.afill_data_party_frame, text="PARTY: ",
                                                            text_color="grey", font=(fn_DSM, 14))
                self.poli_data_party_text = ctk.CTkLabel(self.afill_data_party_frame,
                                                             text=f"{poli_data_party} ",
                                                             text_color=w_f5, font=(fn_DSM, 14))

                self.afill_data_position_frame = ctk.CTkFrame(self.affil_data_sframe, fg_color=metal_dark1,
                                                                  height=75)
                self.poli_data_position_lbl = ctk.CTkLabel(self.afill_data_position_frame, text="POSITION:",
                                                               text_color="grey",
                                                               font=(fn_DSM, 14))
                self.poli_data_position_text = ctk.CTkLabel(self.afill_data_position_frame,
                                                                text=f"{poli_data_position} ",
                                                                text_color=w_f5, font=(fn_DSM, 14))

                self.afill_data_state_frame = ctk.CTkFrame(self.affil_data_sframe, fg_color=metal_dark1, height=75)
                self.poli_data_state_lbl = ctk.CTkLabel(self.afill_data_state_frame, text="STATE: ",
                                                            text_color="grey",
                                                            font=(fn_DSM, 14))
                self.poli_data_state_text = ctk.CTkLabel(self.afill_data_state_frame,
                                                             text=f"{poli_data_state} ",
                                                             text_color=w_f5, font=(fn_DSM, 14))

                # CONTACTS
                self.contact_frame = ctk.CTkFrame(self.affil_contact_bg_frame, fg_color=metal_dark5)
                self.poli_contact_cat_frame = ctk.CTkButton(self.contact_frame, text="Contacts",
                                                                text_color=w_f5, font=(fn_DSM, 16),
                                                                fg_color=ash_b, hover_color=moonphasec)
                self.poli_contact_data_frame = ctk.CTkFrame(self.contact_frame, height=150, fg_color=metal_dark1)
                self.poli_contact_web_frame = ctk.CTkFrame(self.poli_contact_data_frame, height=50,
                                                               fg_color=metal_dark1)
                self.poli_data_web_lbl = ctk.CTkLabel(self.poli_contact_web_frame, text="WEBSITE:",
                                                          text_color="grey",
                                                          font=(fn_DSM, 14))
                self.poli_data_web_text = ctk.CTkLabel(self.poli_contact_web_frame,
                                                           text=f"{poli_data_website}", text_color=w_f5,
                                                           font=(fn_DSM, 14))

                self.poli_contact_email_frame = ctk.CTkFrame(self.poli_contact_data_frame, height=50,
                                                                 fg_color=metal_dark1)
                self.poli_data_email_lbl = ctk.CTkLabel(self.poli_contact_email_frame, text=f"EMAIL:",
                                                            text_color="grey",
                                                            font=(fn_DSM, 14))
                self.poli_data_email_text = ctk.CTkLabel(self.poli_contact_email_frame,
                                                             text=f"{poli_data_email}",
                                                             text_color=w_f5,
                                                             font=(fn_DSM, 14))

                self.poli_contact_soc_med_frame = ctk.CTkFrame(self.poli_contact_data_frame, height=50,
                                                                   fg_color=metal_dark1)
                self.poli_data_soc_med_lbl = ctk.CTkLabel(self.poli_contact_soc_med_frame, text=f"SOCIAL MEDIA:",
                                                              text_color="grey",
                                                              font=(fn_DSM, 14))
                self.poli_data_soc_med_text = ctk.CTkLabel(self.poli_contact_soc_med_frame,
                                                               text=f"{poli_data_social_media}",
                                                               text_color=w_f5,
                                                               font=(fn_DSM, 14))

                self.term_frame = ctk.CTkFrame(self.contact_frame, height=100, fg_color=metal_dark5)

                self.term_start_frame = ctk.CTkFrame(self.term_frame, height=100, width=160, fg_color=metal_dark5)
                self.poli_data_term_start_lbl = ctk.CTkLabel(self.term_start_frame, text="TERM START:",
                                                                 text_color="grey",
                                                                 font=(fn_DSM, 14))
                self.poli_data_term_start_text = ctk.CTkLabel(self.term_start_frame,
                                                                  text=f"{poli_data_term_start}",
                                                                  text_color=w_f5,
                                                                  font=(fn_DSM, 14))

                self.term_end_frame = ctk.CTkFrame(self.term_frame, height=100, fg_color=metal_dark5)
                self.poli_data_term_end_lbl = ctk.CTkLabel(self.term_end_frame,
                                                               text="TERM END: ",
                                                               text_color="grey",
                                                               font=(fn_DSM, 14))

                self.poli_data_term_end_text = ctk.CTkLabel(self.term_end_frame,
                                                                text=f"{poli_data_term_end}",
                                                                text_color=w_f5,
                                                                font=(fn_DSM, 14))

                self.bottom_frame = ctk.CTkFrame(self.poli_temp_poli_agenda, width=790, fg_color=metal_dark5)

                self.stance_frame = ctk.CTkFrame(self.bottom_frame, fg_color=metal_dark5)
                self.stance_cat_frame = ctk.CTkButton(self.stance_frame, text="Stances", text_color=w_f5,
                                                      font=(fn_DSM, 14),
                                                      fg_color=ash_b, hover_color=moonphasec)
                self.stance_data_sframe = ctk.CTkScrollableFrame(self.stance_frame, fg_color=metal_dark5,
                                                                 orientation="horizontal",
                                                                 scrollbar_button_color=metal_dark1,
                                                                 scrollbar_button_hover_color=metal_dark5)
                self.poli_data_stances_text = ctk.CTkLabel(self.stance_data_sframe,
                                                           text=f"{poli_data_stances}",text_color=w_f5,
                                                           font=(fn_DSM, 14))

                self.achievement_frame = ctk.CTkFrame(self.bottom_frame, fg_color=metal_dark5)
                self.achievement_sframe = ctk.CTkScrollableFrame(self.bottom_frame, fg_color=metal_dark5,
                                                                 orientation="horizontal",
                                                                 scrollbar_button_color=metal_dark5,
                                                                 scrollbar_button_hover_color=metal_dark5)
                self.achievement_cat_frame = ctk.CTkButton(self.achievement_frame, text="Achievements", text_color=w_f5,
                                                           font=(fn_DSM, 14),
                                                           fg_color=ash_b, hover_color=moonphasec)
                self.achievement_data_sframe = ctk.CTkScrollableFrame(self.achievement_frame, fg_color=metal_dark5,
                                                                      orientation="horizontal",
                                                                      scrollbar_button_color=metal_dark1,
                                                                      scrollbar_button_hover_color=metal_dark5)
                self.achievement_data_text = ctk.CTkLabel(self.achievement_data_sframe,
                                                          text=f"{poli_data_achievement}",
                                                          text_color=w_f5, font=(fn_DSM, 14))



                self.heart_btn_frame = ctk.CTkFrame(self.poli_temp_poli_agenda, width=400, fg_color=metal_dark5)


                self.heart_line_image = ctk.CTkImage(dark_image=Image.open("Icons/heart-line.png")
                                                         , light_image=Image.open("Icons/heart-line.png")
                                                         , size=(80, 80))
                self.heart_fill_image = ctk.CTkImage(dark_image=Image.open("Icons/heart-fill.png")
                                                         , light_image=Image.open("Icons/heart-fill.png")
                                                         , size=(80, 80))


                loved_poli = [False]
                if is_politician_hearted(user_id, poli_data_id):
                    loved_poli[0] = True
                    heart_image = self.heart_fill_image
                else:
                    loved_poli[0] = False
                    heart_image = self.heart_line_image


                heart_btn = ctk.CTkButton(
                    self.heart_btn_frame,
                    command=lambda: heart_poli(self),
                    text="",
                    width=40,
                    height=100,
                    image=heart_image,
                    fg_color=metal_dark5,
                    border_width=0,
                    corner_radius=15,
                    hover_color=metal_dark1
                )


                # 5. Define the heart/unheart toggle function
                def heart_poli(self):
                    if loved_poli[0]:
                        loved_poli[0] = False
                        heart_btn.configure(image=self.heart_line_image, text="")
                        unheart_politicians(user_id, poli_data_id)
                        print(f"UNHEART POLI: {poli_data_id}")
                    else:
                        loved_poli[0] = True
                        heart_btn.configure(image=self.heart_fill_image, text="")
                        heart_politicians(user_id, poli_data_id)
                        print(f"HEART POLI: {poli_data_id}")


                # PACKING =========  =========  =========  =========  =========  =========  =========

                # CARD PACKING
                self.card.pack(fill="both", expand=True, pady=10)

                # PACK SUBFRAMES
                self.poli_temp_header.pack_propagate(False)
                self.poli_temp_main_data.pack_propagate(False)
                self.poli_temp_poli_bg.pack_propagate(False)
                self.poli_temp_poli_agenda.pack_propagate(False)

                self.poli_temp_header.pack(fill="x")
                self.poli_temp_main_data.pack(fill="x")
                self.poli_temp_poli_bg.pack(fill="x", pady=(10, 5))
                self.poli_temp_poli_agenda.pack(fill="x", pady=(5, 10))


                # HEADER
                self.profile_header.pack_propagate(False)
                self.profile_header.pack(side=ctk.LEFT, padx=10, pady=10)

                # MAIN DATA
                self.data_a_frame.pack_propagate(False)
                self.data_a_frame.pack(fill="both", anchor="e", expand=True, side=ctk.LEFT)
                self.data_a_left_frame.pack(side=ctk.LEFT, anchor="e", fill="both", pady=10, padx=(10, 5),
                                                expand=True)
                self.poli_fullname.pack(anchor="w", pady=10, padx=10)

                self.data_a_left_frame_b.pack_propagate(False)
                self.data_a_left_frame_b.pack(fill="x", expand=True, anchor="s")
                self.data_a_left_frame_b_age.pack_propagate(False)
                self.data_a_left_frame_b_bdate.pack_propagate(False)

                self.data_a_left_frame_b_age.pack(fill="x", padx=5)
                self.data_a_left_frame_b_bdate.pack(fill="x", expand=True, pady=(0, 10), padx=5)

                self.poli_age_lbl.pack(side=ctk.LEFT, anchor="nw", pady=5, padx=(10, 5))
                self.poli_age.pack(anchor="nw", pady=5, padx=(0, 5))
                self.poli_data_birthdate_lbl.pack(side=ctk.LEFT, anchor="nw", pady=5, padx=(10, 5))
                self.poli_data_birthdate.pack(side=ctk.LEFT, anchor="nw", pady=5, padx=(0, 5))


                # right
                self.data_a_right_frame.pack_propagate(False)
                self.data_a_right_frame.pack(side=ctk.LEFT, anchor="e", fill="both", pady=10, padx=(5, 10),expand=True)
                self.data_a_right_frame_bp.pack_propagate(False)
                self.data_a_right_frame_exp_y.pack_propagate(False)

                self.data_a_right_frame_bp.pack(fill="x", expand=True, pady=5, padx=5)
                self.data_a_right_frame_exp_y.pack(fill="x", expand=True, pady=5, padx=5)

                self.poli_data_birthplace.pack(side=ctk.RIGHT, anchor="ne", pady=10, padx=(0, 10))
                self.poli_data_birthplace_lbl.pack(anchor="ne", pady=10, padx=(10, 5))
                self.poli_data_exp_years.pack(side=ctk.RIGHT, anchor="ne", pady=10, padx=(0, 10))
                self.poli_data_exp_years_lbl.pack(anchor="ne", pady=10, padx=(10, 5))




                # politician backgroundds
                self.educ_bg_frame.pack_propagate(False)
                self.educ_bg_frame.pack(side=ctk.LEFT, fill="y", padx=(0, 5), anchor="w")
                self.educ_cat_frame.pack(fill="x", pady=(10, 5), padx=10)
                self.educ_x_bio_frame.pack_propagate(False)
                self.educ_x_bio_frame.pack(fill="both", pady=(5, 10), padx=10, expand=True)
                self.educ_data_frame.pack_propagate(False)
                self.educ_data_frame.pack(fill="both", expand=True)
                self.educ_data_sframe.pack(fill="both", expand=True, padx=5)
                self.poli_data_education_text.pack(pady=0, padx=10, anchor="nw")

                # biograph
                self.biography_data_frame.pack_propagate(False)
                self.biography_data_frame.pack(fill="both", pady=(5, 0), expand=True)
                self.biography_data_frame_lbl.pack(anchor="nw", pady=(5, 2), padx=(21, 10))
                self.biography_data_sframe.pack(fill="both", expand=True, pady=5, padx=5)
                self.poli_data_biography_text.pack(pady=5, padx=10, anchor="nw")

                # politican affiliation
                self.affil_contact_bg_frame.pack_propagate(False)
                self.afill_frame.pack_propagate(False)
                self.affil_contact_bg_frame.pack(side=ctk.LEFT, fill="both", expand=True)
                self.afill_frame.pack(side=ctk.LEFT, fill="both", expand=True)
                self.poli_affil_cat_frame.pack(fill="x", pady=(10, 5), padx=(10))
                self.affil_data_sframe.pack(fill="both", expand=True, padx=10, pady=(5, 10))

                self.afill_data_party_frame.pack_propagate(False)
                self.afill_data_position_frame.pack_propagate(False)
                self.afill_data_state_frame.pack_propagate(False)

                self.afill_data_party_frame.pack(fill="x", expand=True)
                self.afill_data_position_frame.pack(fill="x", expand=True)
                self.afill_data_state_frame.pack(fill="x", expand=True)

                self.poli_data_party_lbl.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(10, 5))
                self.poli_data_position_lbl.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(10, 5))
                self.poli_data_state_lbl.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(10, 5))

                self.poli_data_party_text.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(0, 10))
                self.poli_data_position_text.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(0, 10))
                self.poli_data_state_text.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(0, 10))



                # politician contacts
                self.contact_frame.pack_propagate(False)
                self.contact_frame.pack(side=ctk.LEFT, fill="both", expand=True)
                self.poli_contact_cat_frame.pack(fill="x", pady=(10, 5), padx=10)
                self.poli_contact_data_frame.pack_propagate(False)
                self.poli_contact_data_frame.pack(fill="both", pady=(5, 10), padx=10)

                self.poli_contact_web_frame.pack_propagate(False)
                self.poli_contact_email_frame.pack_propagate(False)
                self.poli_contact_soc_med_frame.pack_propagate(False)

                self.poli_contact_web_frame.pack(padx=5, fill="both", expand=True)
                self.poli_contact_email_frame.pack(padx=5, fill="both", expand=True)
                self.poli_contact_soc_med_frame.pack(padx=5, fill="both", expand=True)

                self.poli_data_web_lbl.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(10, 10))
                self.poli_data_web_text.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(0, 10))

                self.poli_data_email_lbl.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(10, 10))
                self.poli_data_email_text.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(0, 10))

                self.poli_data_soc_med_lbl.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(10, 10))
                self.poli_data_soc_med_text.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(0, 10))

                self.term_frame.pack_propagate(False)
                self.term_frame.pack(expand=True, padx=10, fill="x", pady=(0, 10))

                self.term_start_frame.pack_propagate(False)
                self.term_start_frame.pack(fill="y", side=ctk.LEFT, padx=(0, 5))
                self.poli_data_term_start_lbl.pack(anchor="nw", pady=(0, 2), padx=10)
                self.poli_data_term_start_text.pack(anchor="nw", pady=(0, 10), padx=10)

                self.term_end_frame.pack_propagate(False)
                self.term_end_frame.pack(fill="both", expand=True, side=ctk.LEFT, padx=(5, 0))
                self.poli_data_term_end_lbl.pack(anchor="nw", pady=(0, 2), padx=10)
                self.poli_data_term_end_text.pack(anchor="nw", pady=(0, 10), padx=10)

                # stances
                self.bottom_frame.pack_propagate(False)
                self.bottom_frame.pack(fill="both", side=ctk.LEFT, padx=(10, 0), pady=(10, 0))

                self.stance_frame.pack_propagate(False)
                self.stance_frame.pack(side=ctk.LEFT, fill="both", expand=True)
                self.stance_cat_frame.pack(anchor="nw", pady=5, padx=10)
                self.stance_data_sframe.pack(fill="both", expand=True, padx=10)
                self.poli_data_stances_text.pack(anchor="nw", pady=10)

                self.achievement_frame.pack_propagate(False)
                self.achievement_frame.pack(side=ctk.LEFT, fill="both", expand=True)
                self.achievement_cat_frame.pack(anchor="nw", pady=5, padx=10)
                self.achievement_data_sframe.pack(fill="both", expand=True, padx=10)
                self.achievement_data_text.pack(anchor="nw", pady=10)



                # heart button
                self.heart_btn_frame.pack_propagate(False)
                self.heart_btn_frame.pack(fill="both", side=ctk.LEFT)
                heart_btn.pack(pady=10, padx=10)



            # PAGE PACKING ============== ============== ============== ============== ============== ==============
            self.feed_wrapper.pack_propagate(False)
            self.feed_wrapper.pack(fill="both",expand=True)

            self.feed_sidebar.pack_propagate(False)
            self.feed_sidebar.pack(side=ctk.LEFT,padx=(0,5))
            self.sb_logo_frame.pack(padx=10,pady=5)
            self.sb_logo_frame.pack_propagate(False)
            self.h_elect_logo.pack(pady=10)

            self.sb_button_frame.pack(fill="both",pady=(5,10),padx=10)
            self.user_feed.pack(pady=10,padx=10)
            self.user_hearts.pack(pady=10, padx=10)
            self.logout.pack(pady=10, padx=10)

            self.db_hero.pack_propagate(False)
            self.db_hero.pack(side=ctk.LEFT, pady=0, padx=(5, 0))

            self.feed_header.pack_propagate(False)
            self.feed_header.pack(fill="x",expand=True,pady=(0,10))

            self.feed_header_left.pack_propagate(False)
            self.feed_header_right.pack_propagate(False)

            self.feed_header_left.pack(side=ctk.LEFT,fill="both",pady=5,padx=5)
            self.header_left_position_title.pack(side=ctk.LEFT,anchor="w",expand=True)
            self.feed_header_right.pack(side=ctk.LEFT,fill="both", expand=True, pady=5, padx=5)



            self.feed_content_frame.pack_propagate(False)
            self.feed_content_frame.pack(fill="both",expand=True)


            self.main_input_div.pack_propagate(False)
            self.main_input_div.pack(fill="both",expand=True)




            # DYNAMICS PACKING
            self.feed_input_title_frame.pack_propagate(False)
            self.feed_input_title_frame_left.pack_propagate(False)
            self.feed_input_title_frame_right.pack_propagate(False)

            self.feed_input_title_frame.pack(fill="both", expand=True)
            self.feed_input_title_frame_left.pack(side=ctk.LEFT, fill="both", expand=True, pady=5, padx=5)
            self.feed_input_title_icon.pack(side=ctk.LEFT,anchor="w",padx=(20,5))
            self.feed_input_title.pack(side=ctk.LEFT,anchor="w", pady=10, padx=(5, 20))

            self.feed_input_title_frame_right.pack(side=ctk.LEFT, fill="both", expand=True, pady=5, padx=5)
            self.feed_main_scroll.pack(fill="both", expand=True)

            self.clicked_profile = False

            def toggle_edit_profile(self):
                if self.clicked_profile:
                    self.clicked_profile = False
                    self.admin_profile.configure(fg_color=metal_dark5)
                    load_feed_w_poli(self,published_poli_data,from_feed=False)
                    print("UNCLICKED PROFILE")

                else:

                    for widget in self.feed_input_title_frame_left.winfo_children():
                        widget.destroy()

                    self.edit_profile_icon = ctk.CTkImage(light_image=Image.open("Icons/edit-2-fill.png"),
                                                          dark_image=Image.open("Icons/edit-2-fill.png"),
                                                          size=(25, 25))
                    self.edit_profile_frame_icon_holder = ctk.CTkLabel(self.feed_input_title_frame_left, text="",
                                                                       image=self.edit_profile_icon)

                    self.mg_table_title_text = ctk.CTkLabel(self.feed_input_title_frame_left, text="Edit Profile",
                                                            font=(fn_DSM, 20), text_color=w_f5)

                    self.edit_profile_frame_icon_holder.pack(side=ctk.LEFT, padx=(10, 5))
                    self.mg_table_title_text.pack(side=ctk.LEFT, anchor="w", padx=(0, 10))

                    for widget in self.feed_main_scroll.winfo_children():
                        widget.destroy()

                    self.clicked_profile = True
                    self.admin_profile.configure(fg_color=ash_c)
                    show_edit_profile(self)
                    print("CLICKED PROFILE")

            def show_edit_profile(self):

                # EDIT INPUT  ===== ===== ===== ===== ===== ===== ===== ===== ===== ===== =====
                self.edit_profile_frame = ctk.CTkFrame(self.feed_main_scroll, fg_color=metal_dark5, height=700,
                                                       corner_radius=0)

                self.edit_input_frame = ctk.CTkFrame(self.edit_profile_frame, height=300, fg_color=metal_dark5)
                self.edit_button_frame = ctk.CTkFrame(self.edit_profile_frame, height=100, fg_color=metal_dark1)
                self.edit_pframe_left = ctk.CTkFrame(self.edit_input_frame, fg_color=metal_dark3)
                self.edit_pframe_right = ctk.CTkFrame(self.edit_input_frame, fg_color=metal_dark3)






                self.eye_close_icon = ctk.CTkImage(light_image=Image.open("Icons/eye-close-fill.png"),
                                                   dark_image=Image.open("Icons/eye-close-fill.png"),
                                                   size=(20, 20))
                self.eye_open_icon = ctk.CTkImage(light_image=Image.open("Icons/eye-fill.png"),
                                                  dark_image=Image.open("Icons/eye-fill.png"),
                                                  size=(20, 20))
                # INPUTS ===== ========== ===== ========== ===== ========== ===== ==========/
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



                # PACKING ============================== ========================= ==================
                self.edit_profile_frame.pack_propagate(False)
                self.edit_profile_frame.pack(fill="both", expand=True, anchor="n")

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

                self.edit_update_btn.pack(pady=(10, 20))



                #  PASTE DATA ON INPUTS
                def paste_users_data(self):

                    def display_image_from_bytes(self, image_bytes):

                        try:
                            image = Image.open(io.BytesIO(image_bytes))
                            image = image.resize((150, 150))

                            user_image = ctk.CTkImage(light_image=image, dark_image=image, size=(150, 150))
                            self.user_ctk_image = user_image

                            self.profile_pfp_holder.configure(image=user_image, text="")

                            image_bytes = self.user_profile_pic

                        except Exception as e:
                            default_profile_image = ctk.CTkImage(
                                light_image=Image.open("Images/Default_User_Profile.png"),
                                dark_image=Image.open("Images/Default_User_Profile.png"),
                                size=(150, 150))

                            self.profile_pfp_holder.configure(image=default_profile_image, font=(fn_DSM, 12),
                                                              text="Upload Profile Picture", text_color=w_f5)

                    # DISPLAY DATA
                    self.profile_fullname.insert(0, self.user_fullname)
                    self.profile_username.insert(0, self.user_username)
                    self.profile_email.insert(0, self.user_email)
                    self.profile_password.insert(0, self.user_password)
                    display_image_from_bytes(self, image_bytes=self.user_profile_pic)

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

                except Exception as e:

                    self.admin_profile = ctk.CTkImage(
                        light_image=Image.open("Images/Default_User_Profile.png"),
                        dark_image=Image.open("Images/Default_User_Profile.png"),
                        size=(20, 20))

            set_admin_pfp(self,image_bytes=self.user_profile_pic)
            load_feed_w_poli(self,published_poli_data,from_feed=False)


        create_feed_widgets()

