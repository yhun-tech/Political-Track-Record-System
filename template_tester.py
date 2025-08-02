import customtkinter as ctk
from __init__ import *

from manage_politicians_model import *




class Deploy_Poli(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()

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
            print(appwidth_2)
            print(data_a_frame_s)



            # FRAMES
            self.poli_temp_main_wrapper = ctk.CTkFrame(self,width=app_width,height=app_height,fg_color=metal_dark5)
            self.poli_temp_header = ctk.CTkFrame(self.poli_temp_main_wrapper,fg_color=ash_c,height=50)
            self.poli_temp_main_data = ctk.CTkFrame(self.poli_temp_main_wrapper,fg_color=metal_dark5, height=200)
            self.poli_temp_poli_bg = ctk.CTkFrame(self.poli_temp_main_wrapper, fg_color=metal_dark5, height=300)
            self.poli_temp_poli_agenda = ctk.CTkFrame(self.poli_temp_main_wrapper, fg_color=metal_dark5, height=100)
            self.poli_temp_btn_frame = ctk.CTkFrame(self.poli_temp_main_wrapper,fg_color=metal_dark5,height=100)


            # CONTENTS
            self.profile_header = ctk.CTkFrame(self.poli_temp_main_data,height=180,width=200,fg_color=ash_c,corner_radius=15)
            self.data_a_frame = ctk.CTkFrame(self.poli_temp_main_data,fg_color=metal_dark5)
            self.data_a_left_frame = ctk.CTkFrame(self.data_a_frame, fg_color=metal_dark1)
            self.data_a_right_frame = ctk.CTkFrame(self.data_a_frame, fg_color=metal_dark1)


            self.educ_bg_frame = ctk.CTkFrame(self.poli_temp_poli_bg,fg_color=metal_dark5,width=450)
            self.educ_cat_frame = ctk.CTkButton(self.educ_bg_frame, text="Educational Background",
                                                text_color=w_f5, font=(fn_DSM, 16),
                                                fg_color=sgn_success, hover_color="green")
            self.educ_data_sframe = ctk.CTkScrollableFrame(self.educ_bg_frame, fg_color=metal_dark1)




            self.affil_contact_bg_frame = ctk.CTkFrame(self.poli_temp_poli_bg,fg_color=metal_dark5)

            self.afill_frame = ctk.CTkFrame(self.affil_contact_bg_frame,fg_color=metal_dark5)
            self.poli_affil_cat_frame = ctk.CTkButton(self.afill_frame, text="Political Affiliation",
                                                      text_color=w_f5, font=(fn_DSM, 16),
                                                      fg_color=sgn_warning, hover_color="orange")
            self.affil_data_sframe = ctk.CTkScrollableFrame(self.afill_frame,
                                                            fg_color=metal_dark1)



            self.contact_frame = ctk.CTkFrame(self.affil_contact_bg_frame,fg_color=metal_dark5)
            self.poli_contact_cat_frame =  ctk.CTkButton(self.contact_frame,text="Contacts",
                                               text_color=w_f5,font=(fn_DSM,16),
                                               fg_color=plr_blueb,hover_color=plr_bluea)
            self.poli_contact_data_frame = ctk.CTkFrame(self.contact_frame,height=150,fg_color=metal_dark1)
            self.term_frame = ctk.CTkFrame(self.contact_frame,height=100,fg_color=metal_dark5)
            self.term_start_frame = ctk.CTkFrame(self.term_frame ,height=100,width=150,fg_color=metal_dark2)
            self.term_end_frame = ctk.CTkFrame(self.term_frame , height=100,fg_color=metal_dark2)



            self.stance_frame = ctk.CTkFrame(self.poli_temp_poli_agenda,width=790,fg_color=metal_dark1)
            self.heart_btn_frame = ctk.CTkFrame(self.poli_temp_poli_agenda,width=400,fg_color=metal_dark5)
            self.heart_btn = ctk.CTkButton(self.heart_btn_frame,text="Heart",width=100,
                                           fg_color=metal_dark5,border_width=2,corner_radius=50)








            self.post_btn = ctk.CTkButton( self.poli_temp_btn_frame,text="Post",
                                           fg_color=ash_c,hover_color=moonphasec,
                                           text_color=w_f5,font=(fn_DSM,16),height=30)
            self.discard_btn = ctk.CTkButton(self.poli_temp_btn_frame, text="Discard",
                                             fg_color=metal_dark5,hover_color=moonphasec,
                                             text_color=w_f5, font=(fn_DSM, 16),border_width=2,height=30)





            # PACKING =========  =========  =========  =========  =========  =========  =========
            self.poli_temp_main_wrapper.pack_propagate(False)
            self.poli_temp_poli_bg.pack_propagate(False)
            self.poli_temp_main_wrapper.pack(pady=10,padx=50,fill="y",expand=True)

            self.poli_temp_header.pack_propagate(False)
            self.poli_temp_main_data.pack_propagate(False)
            self.poli_temp_poli_bg.pack_propagate(False)
            self.poli_temp_poli_agenda.pack_propagate(False)

            self.poli_temp_header.pack(fill="x")
            self.poli_temp_main_data.pack(fill="x")
            self.poli_temp_poli_bg.pack(fill="x")
            self.poli_temp_poli_agenda.pack(fill="x")
            self.poli_temp_btn_frame.pack(fill="y",pady=(25,10))





            self.data_a_frame.pack_propagate(False)
            self.educ_bg_frame.pack_propagate(False)
            self.affil_contact_bg_frame.pack_propagate(False)


            # header
            self.profile_header.pack(side=ctk.LEFT,padx=10,pady=10)
            self.data_a_frame.pack(fill="both",anchor="e",expand=True,side=ctk.LEFT)
            self.data_a_left_frame.pack(side=ctk.LEFT,anchor="e", fill="both", pady=10, padx=(10, 5),expand=True)
            self.data_a_right_frame.pack(side=ctk.LEFT, anchor="e", fill="both", pady=10, padx=(5, 10),expand=True)




            self.educ_bg_frame.pack(side=ctk.LEFT,fill="y",padx=(0,5),anchor="w")
            self.educ_cat_frame.pack(fill="x", pady=(10, 5), padx=10)


            self.educ_data_sframe.pack(fill="both", pady=(5, 10), padx=10,expand=True)



            self.affil_contact_bg_frame.pack_propagate(False)

            self.afill_frame.pack_propagate(False)
            self.affil_contact_bg_frame.pack(side=ctk.LEFT,fill="both", expand=True)
            self.afill_frame.pack(side=ctk.LEFT,fill="both",expand=True)
            self.poli_affil_cat_frame.pack(fill="x",pady=(10,5),padx=(10))
            self.affil_data_sframe.pack(fill="both", expand=True, padx=10, pady=(5,10))

            self.contact_frame.pack_propagate(False)
            self.contact_frame.pack(side=ctk.LEFT,fill="both", expand=True)
            self.poli_contact_cat_frame.pack(fill="x", pady=(10,5),padx=10)
            self.poli_contact_data_frame.pack_propagate(False)
            self.poli_contact_data_frame.pack(fill="both",pady=(5,10),padx=10)




            self.term_frame.pack_propagate(False)
            self.term_frame.pack(expand=True,padx=10,fill="x",pady=(0,10))
            self.term_start_frame.pack(fill="y", side=ctk.LEFT, padx=(0, 5))
            self.term_end_frame.pack(fill="both",expand=True,side=ctk.LEFT,padx=(5,0))




            self.stance_frame.pack(fill="both",side=ctk.LEFT,padx=(10,0),pady=0)
            self.heart_btn_frame.pack_propagate(False)
            self.heart_btn_frame.pack(fill="both",side=ctk.LEFT)
            self.heart_btn.pack(pady=30,padx=20,fill="y",expand=True)

            self.post_btn.pack(side=ctk.LEFT,padx=(10,5))
            self.discard_btn.pack(side=ctk.LEFT,padx=(5,10))


        create_show_poli_window(self)



if __name__ == "__main__":

    ppt = Deploy_Poli()
    ppt.mainloop()
