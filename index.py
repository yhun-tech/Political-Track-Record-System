import os
from __init__ import *
import customtkinter as ctk
import tkinter as tk


from admin_contr import  *
from manage_users_model import *

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class Index(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Login")

        app_width = 1366
        app_height = 780

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = int((screen_width / 2) - (app_width / 2))
        y = int((screen_height / 2) - (app_height / 2))
        self.geometry(f"{app_width}x{app_height}+{x}+{y}")





        self.create_widgets()




    def create_widgets(self):
        self.pw_reveal = False

        self.my_auth_hero = ctk.CTkFrame(self, width=1366, height=780, fg_color=metal_dark5)
        self.my_auth_hero.pack_propagate(False)
        self.my_auth_hero.pack()

        self.my_auth_tab = ctk.CTkTabview(self.my_auth_hero, width=1366, height=780,
                                          fg_color=metal_dark5, bg_color=moonphaseb,
                                          segmented_button_unselected_color=plr_blueb,
                                          segmented_button_selected_color=plr_bluea,
                                          segmented_button_fg_color=plr_wbga)
        self.my_auth_tab.pack()

        self.lgn_tab = self.my_auth_tab.add("Login")
        self.sgn_tab = self.my_auth_tab.add("Sign Up")


        # Login
        self.my_lgn_frame = ctk.CTkFrame(self.lgn_tab, width=500, height=550, fg_color=moonphaseb, corner_radius=15)

        self.my_lgn_frame.pack_propagate(False)
        self.my_lgn_frame.pack(pady=(80,20))


        self.my_lgn_wr_title = ctk.CTkLabel(self.my_lgn_frame, text="LOGIN", font=("Poppins",28,"bold"), text_color=w_f5)
        self.my_lgn_wr_title.pack(pady=(60, 0))

        self.my_lgn_wr_desc = ctk.CTkLabel(self.my_lgn_frame, text="Login To Access Your Account", font=fnM1c,
                                           text_color="gray")
        self.my_lgn_wr_desc.pack(pady=(0, 20))

        self.my_lgn_username = ctk.CTkEntry(self.my_lgn_frame, width=300, height=40, font=(fn_DSM,14),
                                            fg_color=moonphaseb, border_color=plr_wbgb, placeholder_text="Username")
        self.my_lgn_username.pack(pady=(20, 10))

        self.my_lgn_password = ctk.CTkEntry(self.my_lgn_frame, width=300, height=40, font=(fn_DSM,14),
                                            fg_color=moonphaseb, border_color=plr_wbgb, placeholder_text="Password",
                                            show="•")
        self.my_lgn_password.pack(pady=10)


        self.my_login_btn = ctk.CTkButton(self.my_lgn_frame, text="Login", width=300, height=40,
                                          fg_color=plr_blueb, hover_color=moonphasec, font=(fn_DSM,14),
                                          command=lambda: check_login_cred
                                          (username_entry=self.my_lgn_username,password_entry=self.my_lgn_password,parent=self))
        self.my_login_btn.pack(pady=(60, 10))










        self.my_sgn_wrapper = ctk.CTkFrame(  self.sgn_tab, width=500, height=550, fg_color=moonphaseb, corner_radius=15)

        self.my_sgn_wrapper.pack_propagate(False)
        self.my_sgn_wrapper.pack(pady=(80,20))

        self.my_sgn_wr_title = ctk.CTkLabel(self.my_sgn_wrapper, text="SIGN UP", font=("Poppins",28,"bold"))
        self.my_sgn_wr_title.pack(pady=(30, 5))

        self.my_sgn_wr_desc = ctk.CTkLabel(self.my_sgn_wrapper, text="Sign Up To The World of Transparency",
                                           font=(fnM1b), text_color=moonphasec)
        self.my_sgn_wr_desc.pack(pady=(5, 20))

        self.my_sgn_full_name = ctk.CTkEntry(self.my_sgn_wrapper, width=300, height=40, font=(fn_DSM,12),
                                             fg_color=moonphaseb, border_color=plr_wbgb, placeholder_text="Fullname")
        self.my_sgn_full_name.pack(pady=(20, 10))

        self.my_sgn_username = ctk.CTkEntry(self.my_sgn_wrapper, width=300, height=40, font=(fn_DSM,14),
                                            fg_color=moonphaseb, border_color=plr_wbgb, placeholder_text="Username")
        self.my_sgn_username.pack(pady=10)

        self.my_sgn_password = ctk.CTkEntry(self.my_sgn_wrapper, width=300, height=40,  font=(fn_DSM,14),
                                            fg_color=moonphaseb, border_color=plr_wbgb, placeholder_text="Password",
                                            show="•")
        self.my_sgn_password.pack(pady=10)



        self.my_signup_btn = ctk.CTkButton(self.my_sgn_wrapper, text="Sign Up", width=300, height=40,
                                           fg_color=plr_blueb, hover_color=moonphasec, font=(fn_DSM,14),
                                           command=lambda: insert_users(self))
        self.my_signup_btn.pack(pady=(60, 10))



if __name__ == "__main__":
    index = Index()
    index.mainloop()


