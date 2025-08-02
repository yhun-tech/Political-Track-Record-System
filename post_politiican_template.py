import customtkinter as ctk
from __init__ import *
from PIL import Image
import io


from manage_politicians_model import *
from admin_contr import *
from manage_users_model import*

class Deploy_Poli(ctk.CTkToplevel):
    def __init__(self,poli_data,poli_id=None,feed_window=None):
        super().__init__()



        self.feed_window = feed_window


        # POLI DATA
        poli_data = get_politician_by_id(poli_id=poli_id)

        self.poli_data_id = poli_id

        self.poli_data_fullname = poli_data[1]
        self.poli_data_party = poli_data[2]
        self.poli_data_position = poli_data[3]
        self.poli_data_state = poli_data[4]
        self.poli_data_term_start = poli_data[5]
        self.poli_data_term_end = poli_data[6]
        self.poli_data_exp_years = poli_data[7]
        self.poli_data_profile_image = poli_data[8]
        self.poli_data_website = poli_data[9]
        self.poli_data_email = poli_data[10]
        self.poli_data_social_media = poli_data[11]
        self.poli_data_biography = poli_data[12]
        self.poli_data_status = poli_data[13]
        self.poli_data_stances = poli_data[14]
        self.poli_data_age = poli_data[16]
        self.poli_data_birthdate = poli_data[17]
        self.poli_data_birthplace = poli_data[18]
        self.poli_data_education = poli_data[19]
        self.poli_data_achievements = poli_data[20]


        # USER DATA




        # SCREEN
        app_width = 1166
        app_height = 800

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = int((screen_width / 2) - (app_width / 2))
        y = int((screen_height / 2) - (app_height / 2))

        def create_show_poli_window(self):

            # WIDGETS ============ ============ ==============

            self.title("Extra Window")
            self.geometry("800x900")
            self.geometry(f"{app_width}x{app_height}+{x}+{y}")

            appwidth_2 = app_width / 2
            data_a_frame_s = 815 / 2

            # FRAMES
            self.poli_temp_main_wrapper = ctk.CTkFrame(self, width=app_width, height=app_height, fg_color=metal_dark5)
            self.poli_temp_header = ctk.CTkFrame(self.poli_temp_main_wrapper, fg_color=ash_c, height=50)
            self.poli_temp_main_data = ctk.CTkFrame(self.poli_temp_main_wrapper, fg_color=metal_dark5, height=200)
            self.poli_temp_poli_bg = ctk.CTkFrame(self.poli_temp_main_wrapper, fg_color=metal_dark5, height=300)
            self.poli_temp_poli_agenda = ctk.CTkFrame(self.poli_temp_main_wrapper, fg_color=metal_dark5, height=100)
            self.poli_temp_btn_frame = ctk.CTkFrame(self.poli_temp_main_wrapper, fg_color=metal_dark5, height=100)




            # HEADER
            self.profile_header = ctk.CTkFrame(self.poli_temp_main_data, height=180, width=200, fg_color=ash_c,
                                               corner_radius=15)
            self.profile_header_holder = ctk.CTkLabel(self.profile_header,text="",image="")







            # MAIN DATA
            self.data_a_frame = ctk.CTkFrame(self.poli_temp_main_data, fg_color=metal_dark5)

            def post_poli_temp(self):
                print(f"Post clicked for {self.poli_data_id}")
                update_poli_status_by_id(poli_id=self.poli_data_id)

            def draft_poli_temp(self):
                print(f"Draft cliced for {self.poli_data_id}")
                draft_poli_status_by_id(poli_id=self.poli_data_id)





            def set_poli_pfp(self, image_bytes):

                try:

                    
                    poli_image = Image.open(io.BytesIO(image_bytes))
                    poli_image =  poli_image.resize((150, 150))

                    poli_pfp_image = ctk.CTkImage(light_image=poli_image, dark_image=poli_image, size=(150, 150))
                    self.poli_ctk_image = poli_pfp_image

                    self.profile_header_holder.configure(image=poli_pfp_image, text="")
                    self.profile_header_holder.pack(fill="both",expand=True,pady=10,padx=10)

                    image_bytes = self.poli_data_profile_image


                except Exception as e:

                    self.poli_profile = ctk.CTkImage(
                        light_image=Image.open("Images/Default_User_Profile.png"),
                        dark_image=Image.open("Images/Default_User_Profile.png"),
                        size=(20, 20))

                    self.profile_header_holder.configure(image=self.poli_data_profile_image, text="")

            set_poli_pfp(self, image_bytes=self.poli_data_profile_image)



            def truncate_text(text, max_length=30):
                if len(text) > max_length:
                    return text[:max_length - 3] + "..."
                return text


            # left
            self.data_a_left_frame = ctk.CTkFrame(self.data_a_frame, fg_color=metal_dark1)
            self.poli_fullname = ctk.CTkLabel(self.data_a_left_frame,
                                               text=f"{truncate_text(self.poli_data_fullname)}",
                                               font=(fn_DSM,24)
                                              ,text_color=w_pure_white)


            self.data_a_left_frame_b = ctk.CTkFrame(self.data_a_left_frame,fg_color=metal_dark1,height=200)
            self.data_a_left_frame_b_age = ctk.CTkFrame(self.data_a_left_frame_b,fg_color=metal_dark1,height=60)
            self.data_a_left_frame_b_bdate = ctk.CTkFrame(self.data_a_left_frame_b, fg_color=metal_dark1,height=100)



            self.poli_age_lbl = ctk.CTkLabel(self.data_a_left_frame_b_age,text="AGE:",font=(fn_DSM,14)
                                              ,text_color="grey")
            self.poli_age = ctk.CTkLabel(self.data_a_left_frame_b_age ,text=f"{self.poli_data_age}",font=(fn_DSM,14)
                                              ,text_color=w_f5)
            self.poli_data_birthdate_lbl = ctk.CTkLabel(self.data_a_left_frame_b_bdate, text="BIRTHDATE: ", font=(fn_DSM, 14)
                                             , text_color="grey")
            self.poli_data_birthdate = ctk.CTkLabel(self.data_a_left_frame_b_bdate,text=f"{self.poli_data_birthdate}",font=(fn_DSM,14)
                                              ,text_color=w_f5)


            # right
            self.data_a_right_frame = ctk.CTkFrame(self.data_a_frame, fg_color=metal_dark1)
            self.data_a_right_frame_bp = ctk.CTkFrame(self.data_a_right_frame, fg_color=metal_dark1,height=90)
            self.data_a_right_frame_exp_y = ctk.CTkFrame(self.data_a_right_frame,fg_color=metal_dark1,height=150)






            self.poli_data_birthplace_lbl = ctk.CTkLabel(self.data_a_right_frame_bp,text="BIRTHPLACE: ",
                                                     font=(fn_DSM,14)
                                                    ,text_color="grey")
            self.poli_data_birthplace = ctk.CTkLabel(self.data_a_right_frame_bp,text=f"{self.poli_data_birthplace}",
                                                     font=(fn_DSM,14)
                                                    ,text_color=w_f5)
            self.poli_data_exp_years_lbl = ctk.CTkLabel(self.data_a_right_frame_exp_y, text="YEARS OF SERVICES: ",
                                                         font=(fn_DSM, 14)
                                                         , text_color="grey")
            self.poli_data_exp_years = ctk.CTkLabel(self.data_a_right_frame_exp_y, text=f"{self.poli_data_exp_years}",
                                                     font=(fn_DSM, 14)
                                                     , text_color=w_f5)






            # EDUCATION
            self.educ_bg_frame = ctk.CTkFrame(self.poli_temp_poli_bg, fg_color=metal_dark5, width=450)
            self.educ_x_bio_frame = ctk.CTkFrame(self.educ_bg_frame,fg_color=metal_dark5)


            self.educ_cat_frame = ctk.CTkButton(self.educ_bg_frame, text="Educational Background",
                                                text_color=w_f5, font=(fn_DSM, 16),
                                                fg_color=ash_b, hover_color=moonphasec)
            self.educ_data_frame = ctk.CTkFrame(self.educ_x_bio_frame,fg_color=metal_dark1,height=100)
            self.educ_data_sframe = ctk.CTkScrollableFrame(self.educ_data_frame, fg_color=metal_dark1,
                                                                height=200,scrollbar_button_hover_color=metal_dark5,
                                                            scrollbar_button_color=metal_dark1)

            self.poli_data_education_text = ctk.CTkLabel(self.educ_data_sframe,
                                                         text=f"{self.poli_data_education}", text_color=w_f5,
                                                         font=(fn_DSM, 14))

            # BIOGRAPHY
            self.biography_data_frame = ctk.CTkFrame(self.educ_x_bio_frame,fg_color=metal_dark1,height=200)
            self.biography_data_frame_lbl = ctk.CTkLabel(self.biography_data_frame,text="BIOGRAPHY",text_color="grey",
                                                         font=(fn_DSM, 14))
            self.biography_data_sframe = ctk.CTkScrollableFrame(self.biography_data_frame,fg_color=metal_dark1,
                                                                height=200,scrollbar_button_hover_color=metal_dark5,
                                                                scrollbar_button_color=metal_dark1)
            self.poli_data_biography_text = ctk.CTkLabel( self.biography_data_sframe,
                                                          text=f"{self.poli_data_biography}",text_color=w_f5,font=(fn_DSM,14))



            # AFFILIATION / CONTACTS
            self.affil_contact_bg_frame = ctk.CTkFrame(self.poli_temp_poli_bg, fg_color=metal_dark5)

            self.afill_frame = ctk.CTkFrame(self.affil_contact_bg_frame, fg_color=metal_dark5)
            self.poli_affil_cat_frame = ctk.CTkButton(self.afill_frame, text="Political Affiliation",
                                                      text_color=w_f5, font=(fn_DSM, 16),
                                                      fg_color=ash_b, hover_color=moonphasec)
            self.affil_data_sframe = ctk.CTkScrollableFrame(self.afill_frame,
                                                            fg_color=metal_dark1, scrollbar_button_color=metal_dark1,scrollbar_button_hover_color=metal_dark1)
            self.afill_data_party_frame = ctk.CTkFrame(self.affil_data_sframe,fg_color=metal_dark1,height=75)
            self.poli_data_party_lbl = ctk.CTkLabel(self.afill_data_party_frame,text="PARTY: ",text_color="grey",font=(fn_DSM,14))
            self.poli_data_party_text = ctk.CTkLabel(self.afill_data_party_frame,text=f"{self.poli_data_party} ",
                                                     text_color=w_f5,font=(fn_DSM,14))

            self.afill_data_position_frame = ctk.CTkFrame(self.affil_data_sframe, fg_color=metal_dark1,height=75)
            self.poli_data_position_lbl = ctk.CTkLabel(self.afill_data_position_frame,text="POSITION:", text_color="grey",
                                                    font=(fn_DSM, 14))
            self.poli_data_position_text = ctk.CTkLabel(self.afill_data_position_frame,text=f"{self.poli_data_position} ",
                                                     text_color=w_f5, font=(fn_DSM, 14))

            self.afill_data_state_frame = ctk.CTkFrame(self.affil_data_sframe, fg_color=metal_dark1,height=75)
            self.poli_data_state_lbl = ctk.CTkLabel(self.afill_data_state_frame,text="STATE: ", text_color="grey",
                                                    font=(fn_DSM, 14))
            self.poli_data_state_text = ctk.CTkLabel(self.afill_data_state_frame,text=f"{self.poli_data_state} ",
                                                     text_color=w_f5, font=(fn_DSM, 14))






            # CONTACTS
            self.contact_frame = ctk.CTkFrame(self.affil_contact_bg_frame, fg_color=metal_dark5)
            self.poli_contact_cat_frame = ctk.CTkButton(self.contact_frame, text="Contacts",
                                                        text_color=w_f5, font=(fn_DSM, 16),
                                                        fg_color=ash_b, hover_color=moonphasec)
            self.poli_contact_data_frame = ctk.CTkFrame(self.contact_frame, height=150, fg_color=metal_dark1)
            self.poli_contact_web_frame = ctk.CTkFrame(self.poli_contact_data_frame, height=50, fg_color=metal_dark1)
            self.poli_data_web_lbl = ctk.CTkLabel( self.poli_contact_web_frame,text="WEBSITE:",text_color="grey",
                                                   font=(fn_DSM,14))
            self.poli_data_web_text = ctk.CTkLabel(self.poli_contact_web_frame, text=f"{self.poli_data_website}", text_color=w_f5,
                                                  font=(fn_DSM, 14))

            self.poli_contact_email_frame = ctk.CTkFrame(self.poli_contact_data_frame, height=50, fg_color=metal_dark1)
            self.poli_data_email_lbl = ctk.CTkLabel(self.poli_contact_email_frame, text=f"EMAIL:",
                                                     text_color="grey",
                                                     font=(fn_DSM, 14))
            self.poli_data_email_text = ctk.CTkLabel(self.poli_contact_email_frame, text=f"{self.poli_data_email}",
                                                   text_color=w_f5,
                                                   font=(fn_DSM, 14))


            self.poli_contact_soc_med_frame = ctk.CTkFrame(self.poli_contact_data_frame, height=50, fg_color=metal_dark1)
            self.poli_data_soc_med_lbl = ctk.CTkLabel(self.poli_contact_soc_med_frame,text=f"SOCIAL MEDIA:",
                                                    text_color="grey",
                                                    font=(fn_DSM, 14))
            self.poli_data_soc_med_text = ctk.CTkLabel(self.poli_contact_soc_med_frame,text=f"{self.poli_data_social_media}",
                                                     text_color=w_f5,
                                                     font=(fn_DSM, 14))

            self.term_frame = ctk.CTkFrame(self.contact_frame, height=100, fg_color=metal_dark5)



            self.term_start_frame = ctk.CTkFrame(self.term_frame, height=100, width=160, fg_color=metal_dark5)
            self.poli_data_term_start_lbl = ctk.CTkLabel(self.term_start_frame, text="TERM START:",
                                                         text_color="grey",
                                                         font=(fn_DSM, 14))
            self.poli_data_term_start_text = ctk.CTkLabel(self.term_start_frame,
                                                          text=f"{self.poli_data_term_start}",
                                                          text_color=w_f5,
                                                          font=(fn_DSM, 14))

            self.term_end_frame = ctk.CTkFrame(self.term_frame, height=100,  fg_color=metal_dark5)
            self.poli_data_term_end_lbl = ctk.CTkLabel(self.term_end_frame,
                                                          text="TERM END: ",
                                                          text_color="grey",
                                                          font=(fn_DSM, 14))

            self.poli_data_term_end_text = ctk.CTkLabel(self.term_end_frame,
                                                          text=f"{self.poli_data_term_end}",
                                                          text_color=w_f5,
                                                          font=(fn_DSM, 14))



            self.bottom_frame = ctk.CTkFrame(self.poli_temp_poli_agenda, width=790, fg_color=metal_dark1)

            self.stance_frame = ctk.CTkFrame(self.bottom_frame,fg_color=metal_dark5)
            self.stance_cat_frame = ctk.CTkButton(   self.stance_frame ,text="Stances",text_color=w_f5,font=(fn_DSM,14),
                                                  fg_color=ash_b,hover_color=moonphasec)
            self.stance_data_sframe = ctk.CTkScrollableFrame(   self.stance_frame ,fg_color=metal_dark1,
                                                             orientation="horizontal",
                                                             scrollbar_button_color=metal_dark1,
                                                             scrollbar_button_hover_color=metal_dark5)
            self.poli_data_stances_text = ctk.CTkLabel(self.stance_data_sframe,
                                                       text=f"{self.poli_data_stances}",text_color=w_f5,font=(fn_DSM,14))




            self.achievement_frame = ctk.CTkFrame(self.bottom_frame,fg_color=metal_dark5)
            self.achievement_sframe = ctk.CTkScrollableFrame(self.bottom_frame,fg_color=metal_dark1,orientation="horizontal",
                                                             scrollbar_button_color=metal_dark1,
                                                             scrollbar_button_hover_color=metal_dark5)
            self.achievement_cat_frame = ctk.CTkButton(self.achievement_frame  ,text="Achievements",text_color=w_f5,font=(fn_DSM,14),
                                                  fg_color=ash_b,hover_color=moonphasec)
            self.achievement_data_sframe = ctk.CTkScrollableFrame(self.achievement_frame ,fg_color=metal_dark1,
                                                             orientation="horizontal",
                                                             scrollbar_button_color=metal_dark1,
                                                             scrollbar_button_hover_color=metal_dark5)
            self.achievement_data_text = ctk.CTkLabel(self.achievement_data_sframe ,
                                                       text=f"{self.poli_data_achievements}",
                                                      text_color=w_f5,font=(fn_DSM,14))



            self.heart_btn_frame = ctk.CTkFrame(self.poli_temp_poli_agenda, width=400, fg_color=metal_dark5)

            self.heart_line_image = ctk.CTkImage(dark_image=Image.open("Icons/heart-line.png")
                                                 ,light_image=Image.open("Icons/heart-line.png")
                                                 ,size=(80,80))
            self.heart_fill_image = ctk.CTkImage(dark_image=Image.open("Icons/heart-fill.png")
                                                 ,light_image=Image.open("Icons/heart-fill.png")
                                                 ,size=(80, 80))


            # check click function
            self.loved_poli = False
            def heart_poli():

                if self.loved_poli:
                    self.loved_poli = False
                    self.heart_btn.configure(image=self.heart_line_image, text="")
                    print("UNHEART POLI")

                else:
                    self.loved_poli = True
                    self.heart_btn.configure(image=self.heart_fill_image, text="")
                    print("HEART POLI")


            self.heart_btn = ctk.CTkButton(self.heart_btn_frame,command=heart_poli,
                                           text="", width=40,height=100,image=self.heart_line_image,
                                           fg_color=metal_dark5, border_width=0, corner_radius=15,
                                           hover_color=metal_dark1)

            def get_politician_status():
                poli_id = self.poli_data_id
                data = get_politician_by_id(poli_id)
                return data[13]

            self.poli_status = get_politician_status()

            if self.poli_status == "Published":
                self.post_poli = True
                post_button_text = "Unpublish"
            else:
                self.post_poli = False
                post_button_text = "Post"


            self.post_btn = ctk.CTkButton(self.poli_temp_btn_frame, text=post_button_text,
                                          command=lambda:toggle_post_poli(),
                                          fg_color=ash_c, hover_color=moonphasec,
                                          text_color=w_f5, font=(fn_DSM, 16), height=30)



            self.discard_btn = ctk.CTkButton(self.poli_temp_btn_frame, text="Discard",
                                             command=lambda:exit_post_poli_window(self),
                                             fg_color=metal_dark5, hover_color=moonphasec,
                                             text_color=w_f5, font=(fn_DSM, 16), border_width=2, height=30)


            self.post_poli = False
            def toggle_post_poli():

                if self.post_poli:
                    self.post_poli = False
                    draft_poli_temp(self)
                    self.post_btn.configure(text="Post")

                else:
                    self.post_poli = True
                    post_poli_temp(self)
                    self.post_btn.configure(text="Unpublish")






            # PACKING =========  =========  =========  =========  =========  =========  =========
            self.poli_temp_main_wrapper.pack_propagate(False)
            self.poli_temp_poli_bg.pack_propagate(False)
            self.poli_temp_main_wrapper.pack(pady=10, padx=50, fill="y", expand=True)

            self.poli_temp_header.pack_propagate(False)
            self.poli_temp_main_data.pack_propagate(False)
            self.poli_temp_poli_bg.pack_propagate(False)
            self.poli_temp_poli_agenda.pack_propagate(False)

            self.poli_temp_header.pack(fill="x")
            self.poli_temp_main_data.pack(fill="x")
            self.poli_temp_poli_bg.pack(fill="x")
            self.poli_temp_poli_agenda.pack(fill="x")
            self.poli_temp_btn_frame.pack(fill="y", pady=(25, 10))

            self.data_a_frame.pack_propagate(False)
            self.educ_bg_frame.pack_propagate(False)
            self.affil_contact_bg_frame.pack_propagate(False)

            # header
            self.profile_header.pack_propagate(False)
            self.profile_header.pack(side=ctk.LEFT, padx=10, pady=10)



            # main data
            self.data_a_frame.pack(fill="both", anchor="e", expand=True, side=ctk.LEFT)
            self.data_a_left_frame.pack(side=ctk.LEFT, anchor="e", fill="both", pady=10, padx=(10, 5), expand=True)
            self.poli_fullname.pack(anchor="w", pady=10, padx=10)

            self.data_a_left_frame_b.pack_propagate(False)
            self.data_a_left_frame_b.pack(fill="x", expand=True, anchor="s")
            self.data_a_left_frame_b_age.pack_propagate(False)
            self.data_a_left_frame_b_bdate.pack_propagate(False)


            self.data_a_left_frame_b_age.pack(fill="x",padx=5)
            self.data_a_left_frame_b_bdate.pack(fill="x",expand=True,pady=(0,10),padx=5)




            self.poli_age_lbl.pack(side=ctk.LEFT,anchor="nw",pady=5,padx=(10,5))
            self.poli_age.pack(anchor="nw",pady=5,padx=(0,5))
            self.poli_data_birthdate_lbl.pack(side=ctk.LEFT,anchor="nw",pady=5,padx=(10,5))
            self.poli_data_birthdate.pack(side=ctk.LEFT,anchor="nw",pady=5,padx=(0,5))



            # right
            self.data_a_right_frame.pack_propagate(False)
            self.data_a_right_frame.pack(side=ctk.LEFT, anchor="e", fill="both", pady=10, padx=(5, 10), expand=True)
            self.data_a_right_frame_bp.pack_propagate(False)
            self.data_a_right_frame_exp_y.pack_propagate(False)


            self.data_a_right_frame_bp.pack(fill="x",expand=True,pady=5,padx=5)
            self.data_a_right_frame_exp_y.pack(fill="x",expand=True,pady=5,padx=5)

            self.poli_data_birthplace.pack(side=ctk.RIGHT,anchor="ne",pady=10,padx=(0,10))
            self.poli_data_birthplace_lbl.pack(anchor="ne", pady=10, padx=(10, 5))
            self.poli_data_exp_years.pack(side=ctk.RIGHT,anchor="ne",pady=10,padx=(0,10))
            self.poli_data_exp_years_lbl.pack(anchor="ne", pady=10, padx=(10, 5))





            # politician backgroundds
            self.educ_bg_frame.pack_propagate(False)
            self.educ_bg_frame.pack(side=ctk.LEFT, fill="y", padx=(0, 5), anchor="w")
            self.educ_cat_frame.pack(fill="x", pady=(10, 5), padx=10)
            self.educ_x_bio_frame.pack_propagate(False)
            self.educ_x_bio_frame.pack(fill="both",pady=(5,10),padx=10,expand=True)
            self.educ_data_frame.pack_propagate(False)
            self.educ_data_frame.pack(fill="both", pady=(5, 5), expand=True)
            self.educ_data_sframe.pack(fill="both",expand=True,pady=5,padx=5)
            self.poli_data_education_text.pack(pady=5,padx=10,anchor="nw")



            # biograph
            self.biography_data_frame.pack_propagate(False)
            self.biography_data_frame.pack(fill="both",pady=(5,0),expand=True)
            self.biography_data_frame_lbl.pack(anchor="nw",pady=(5,2),padx=(21,10))
            self.biography_data_sframe.pack(fill="both",expand=True,pady=5,padx=5)
            self.poli_data_biography_text.pack(pady=5, padx=10,anchor="nw")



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

            self.afill_data_party_frame.pack(fill="x",expand=True)
            self.afill_data_position_frame.pack(fill="x",expand=True)
            self.afill_data_state_frame.pack(fill="x", expand=True)

            self.poli_data_party_lbl.pack(side=ctk.LEFT,anchor="nw", pady=10, padx=(10,5))
            self.poli_data_position_lbl.pack(side=ctk.LEFT,anchor="nw", pady=10, padx=(10,5))
            self.poli_data_state_lbl.pack(side=ctk.LEFT,anchor="nw", pady=10, padx=(10,5))

            self.poli_data_party_text.pack(side=ctk.LEFT,anchor="nw",pady=10,padx=(0,10))
            self.poli_data_position_text.pack(side=ctk.LEFT,anchor="nw", pady=10, padx=(0,10))
            self.poli_data_state_text.pack(side=ctk.LEFT,anchor="nw", pady=10, padx=(0,10))





            # politician contacts
            self.contact_frame.pack_propagate(False)
            self.contact_frame.pack(side=ctk.LEFT, fill="both", expand=True)
            self.poli_contact_cat_frame.pack(fill="x", pady=(10, 5), padx=10)
            self.poli_contact_data_frame.pack_propagate(False)
            self.poli_contact_data_frame.pack(fill="both", pady=(5, 10), padx=10)


            self.poli_contact_web_frame.pack_propagate(False)
            self.poli_contact_email_frame.pack_propagate(False)
            self.poli_contact_soc_med_frame.pack_propagate(False)


            self.poli_contact_web_frame.pack(padx=5,fill="both",expand=True)
            self.poli_contact_email_frame.pack(padx=5,fill="both",expand=True)
            self.poli_contact_soc_med_frame.pack(padx=5,fill="both",expand=True)


            self.poli_data_web_lbl.pack(side=ctk.LEFT,anchor="nw",pady=10,padx=(10,10))
            self.poli_data_web_text.pack(side=ctk.LEFT,anchor="nw",pady=10,padx=(0,10))

            self.poli_data_email_lbl.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(10, 10))
            self.poli_data_email_text.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(0, 10))

            self.poli_data_soc_med_lbl.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(10, 10))
            self.poli_data_soc_med_text.pack(side=ctk.LEFT, anchor="nw", pady=10, padx=(0, 10))






            self.term_frame.pack_propagate(False)
            self.term_frame.pack(expand=True, padx=10, fill="x", pady=(0, 10))

            self.term_start_frame.pack_propagate(False)
            self.term_start_frame.pack(fill="y", side=ctk.LEFT, padx=(0, 5))
            self.poli_data_term_start_lbl.pack(anchor="nw",pady=(10,2),padx=10)
            self.poli_data_term_start_text.pack(anchor="nw",pady=(0,10),padx=10)

            self.term_end_frame.pack_propagate(False)
            self.term_end_frame.pack(fill="both", expand=True, side=ctk.LEFT, padx=(5, 0))
            self.poli_data_term_end_lbl.pack(anchor="nw", pady=(10, 2), padx=10)
            self.poli_data_term_end_text.pack(anchor="nw", pady=(0, 10), padx=10)




            # stances
            self.bottom_frame.pack_propagate(False)
            self.bottom_frame.pack(fill="both", side=ctk.LEFT, padx=(10, 0), pady=(10,0))

            self.stance_frame.pack_propagate(False)
            self.stance_frame.pack(side=ctk.LEFT,fill="both",expand=True)
            self.stance_cat_frame.pack(anchor="nw",pady=5,padx=10)
            self.stance_data_sframe.pack(fill="both",expand=True,padx=10)
            self.poli_data_stances_text.pack(anchor="nw",pady=10)


            self.achievement_frame.pack_propagate(False)
            self.achievement_frame.pack(side=ctk.LEFT,fill="both",expand=True)
            self.achievement_cat_frame.pack(anchor="nw",pady=5,padx=10)
            self.achievement_data_sframe.pack(fill="both",expand=True,padx=10)
            self.achievement_data_text.pack(anchor="nw",pady=10)




            # heart button
            self.heart_btn_frame.pack_propagate(False)
            self.heart_btn_frame.pack(fill="both", side=ctk.LEFT)
            self.heart_btn.pack(pady=10,padx=10)



            #  buttons
            self.post_btn.pack(side=ctk.LEFT, padx=(10, 5))
            self.discard_btn.pack(side=ctk.LEFT, padx=(5, 10))






        create_show_poli_window(self)

