import customtkinter as ctk

from tkinter import filedialog
from __init__ import *
from PIL import Image, ImageTk
from manage_politicians_model import *
import io
import base64

sidebar_width = 200
main_content_width = 1166
data_frame_width = 350

hd_nav = main_content_width / 2
hd_nav_left = hd_nav
hd_nav_right = hd_nav

position_hierarchy = {
    "National": ["President", "Vice President", "Senator"],
    "District": ["District Representative", "Party List Representative"],
    "Provincial": ["Governor", "Vice Governor", "Provincial Board Member"],
    "City": ["Mayor", "Vice Mayor", "City Councilor"],
    "Barangay": ["Barangay Captain", "Barangay Councilor"],
    "Youth Council": ["SK Chairperson", "SK Councilor"]
}


app_width = 300
app_height = 600

def show_add(self):

    for widget in self.poli_header_left.winfo_children():
        widget.destroy()

    self.add_poli = ctk.CTkButton(self.poli_header_left, text="Add", command=lambda: show_add(self),
                                  text_color=w_f5,
                                  fg_color=metal_dark1,hover_color=ash_c,
                                  border_color="gray",border_width=1)

    self.add_poli.grid(row=0, column=1, padx=15, pady=10)



    for widget in self.main_input_frame.winfo_children():
            widget.destroy()


    # IMAGES ============= ============= ============== ================ ============== ==============
    self.add_image = ctk.CTkImage(
        light_image=Image.open("Icons/add-fill.png"), dark_image=Image.open("Icons/add-fill.png"),
        size=imgszb)

    # =========== ============ ==============  ============== =============== ===========  ============



    self.frame_title = ctk.CTkFrame(self.main_input_frame, height=50, fg_color=metal_dark5)

    self.add_poli_text = ctk.CTkLabel(self.frame_title , text="Add Politicians", text_color=w_f5,
                                      font=(fnM2))
    self.add_poli_text_img = ctk.CTkLabel(self.frame_title , text="", image=self.add_image)

    self.add_input_wrapper = ctk.CTkFrame(self.main_input_frame, width=main_content_width,
                                          fg_color=metal_dark5)

    self.add_input_left = ctk.CTkFrame(self.add_input_wrapper, fg_color=metal_dark5,
                                       width=700, height=490)



    self.add_input_right = ctk.CTkFrame(self.add_input_wrapper, fg_color=metal_dark5,
                                        width=300, height=490)




    # ENTRY LEFT ================================================= =================================================
    self.poli_fullname = ctk.CTkEntry(self.add_input_left, width=300,height=30,
                                      font=(fnM1c), placeholder_text="Full Name",
                                      text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_age = ctk.CTkEntry(self.add_input_left,width=300,height=30,font=(fnM1c),
                                 placeholder_text="Age",
                                 text_color=w_f5, fg_color=metal_dark5, border_width=2)
    self.poli_party = ctk.CTkEntry(self.add_input_left, width=300,height=30,
                                   font=(fnM1c), placeholder_text="Party",
                                   text_color=w_f5, fg_color=metal_dark5, border_width=2)
    self.poli_birth_date = ctk.CTkEntry(self.add_input_left, width=300, height=30, font=(fnM1c),
                                 placeholder_text="Birth Date",
                                 text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.dropdown_frame = None

    screen_width = self.winfo_screenwidth()
    screen_height = self.winfo_screenheight()
    x = int((screen_width / 2) - (app_width / 2))
    y = int((screen_height / 2) - (app_height / 2))


    def show_dropdown(self):

        self.dropdown = ctk.CTkToplevel(self)
        self.dropdown.geometry(f"{app_width}x{app_height}+{x}+{y}")
        self.dropdown.title("Select Positions")

        if self.dropdown_frame:
            self.dropdown_frame.destroy()

        self.dropdown_frame = ctk.CTkScrollableFrame(self.dropdown, corner_radius=10,fg_color=metal_dark5)
        self.dropdown_frame.pack(fill="both",expand=True,pady=10)


        for category, positions in position_hierarchy.items():
            category_label = ctk.CTkLabel(self.dropdown_frame, text=category, font=(fn_DSM,14))
            category_label.pack(anchor="w", padx=10, pady=20)

            if category == "National":category_label.configure(fg_color="red",corner_radius=8)
            elif category == "District":category_label.configure(fg_color=tlr_purple_4,corner_radius=8)
            elif category == "Provincial":category_label.configure(fg_color="orange",corner_radius=8)
            elif category == "City":category_label.configure(fg_color=plr_bluea, corner_radius=8)
            elif category == "Barangay":category_label.configure(fg_color="green", corner_radius=8)
            elif category == "Youth Council":category_label.configure(fg_color=metal_dark4, corner_radius=8)
            else:
                category_label.configure(fg_color=metal_dark5, corner_radius=8)

            for pos in positions:
                pos_btn = ctk.CTkButton(self.dropdown_frame, text=pos,width=250,height=28,
                                        command=lambda p=pos: select_position(self,p),
                                        fg_color="gray25", hover_color="gray40")
                pos_btn.pack(anchor="w", padx=20, pady=2)


    def select_position(self, position):
        self.poli_position.delete(0, END)
        self.poli_position.insert(0,position)

        self.dropdown.destroy()

    self.position_frame = ctk.CTkFrame(self.add_input_left,fg_color=metal_dark5,width=300,height=30)
    self.poli_position = ctk.CTkEntry(self.position_frame, height=30,fg_color=metal_dark5,
                                      font=(fnM1c), placeholder_text="Position")
    self.poli_choose_position = ctk.CTkButton(self.position_frame,width=30,fg_color=metal_dark4,hover_color=moonphasec,
                                              text="Select Position",font=(fn_DSM,12),
                                              command=lambda:show_dropdown(self))



    self.poli_birth_place = ctk.CTkEntry(self.add_input_left, width=300, height=30, font=(fnM1c),
                                        placeholder_text="Birth Place",
                                        text_color=w_f5, fg_color=metal_dark5, border_width=2)


    self.poli_exp_years = ctk.CTkEntry(self.add_input_left, width=300,height=30,
                                       font=(fnM1c), placeholder_text="Experience Years",
                                       text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_contact_email = ctk.CTkEntry(self.add_input_left, width=300, height=30,
                                           font=(fnM1c), placeholder_text="Contact Email",
                                           text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_state = ctk.CTkEntry(self.add_input_left,width=300,height=30,
                                   font=(fnM1c), placeholder_text="State",
                                   text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_social_media = ctk.CTkEntry(self.add_input_left,width=300,height=30,
                                          font=(fnM1c), placeholder_text="Social Media",
                                          text_color=w_f5,  fg_color=metal_dark5, border_width=2)

    self.poli_term_frame = ctk.CTkFrame(self.add_input_left, width=300, height=70, fg_color=metal_dark3)

    self.poli_term_start_label = ctk.CTkLabel(self.poli_term_frame, text="Term Start",
                                              font=(fnM1b), text_color=w_main_white)
    self.poli_term_end_label = ctk.CTkLabel(self.poli_term_frame, text="Term End",
                                            font=(fnM1b), text_color=w_main_white)

    self.poli_term_start = ctk.CTkEntry(self.poli_term_frame, width=100, placeholder_text="[YYYY-MM-DD]",
                                        text_color=w_f5, fg_color=metal_dark5, border_width=2)
    self.poli_term_end = ctk.CTkEntry(self.poli_term_frame, width=100, placeholder_text="[YYYY-MM-DD]",
                                      text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_stance_frame = ctk.CTkFrame(self.add_input_left,width=300,height=70,fg_color=metal_dark5)
    self.poli_stances_lbl = ctk.CTkLabel(self.poli_stance_frame, text="Stances",text_color=w_f5,font=(fn_DSM,12))
    self.poli_stances = ctk.CTkTextbox(self.poli_stance_frame, width=300, height=50,
                                     font=(fnM1c),
                                     text_color=w_f5, fg_color=metal_dark5, border_width=2)
    self.poli_website = ctk.CTkEntry(self.add_input_left, width=300,height=30,
                                     font=(fnM1c), placeholder_text="Website",
                                     text_color=w_f5, fg_color=metal_dark5, border_width=2)
    self.poli_achievements = ctk.CTkEntry(self.add_input_left, width=300, height=30,
                                          font=(fnM1c), placeholder_text='Achievements',
                                          text_color=w_f5, fg_color=metal_dark5, border_width=2)






    # ENTRY RIGHT =================================================  ================================================= =================================================
    self.poli_profile_image_path = None
    self.poli_profile_image_data = None

    def select_image_and_store(self):
        filetypes = [("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
        file_path = filedialog.askopenfilename(title="Select Image", filetypes=filetypes)

        if file_path:
            self.poli_profile_image_path = file_path

            with open(file_path, "rb") as image_file:
                self.poli_profile_image_data = image_file.read()

            # Load and display image
            pil_image = Image.open(file_path)
            pil_image = pil_image.resize((150, 150))
            ctk_image = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(150, 150))

            self.poli_ctk_image = ctk_image
            self.poli_profile_image_button.configure(text="Image Selected")
            self.poli_image_holder.configure(image=ctk_image, text="")

            print(f"Image path stored: {file_path}")

        else:
            self.poli_profile_image_data = None
            self.poli_profile_image_path = None
            print("No file selected.")




    self.poli_image_frame = ctk.CTkFrame(self.add_input_right,fg_color=metal_dark3,height=200,width=300)
    self.poli_image_holder = ctk.CTkButton(self.poli_image_frame,text="",
                                           fg_color=metal_dark3,hover_color=metal_dark3,
                                           height=150,width=200)



    self.poli_profile_image_button = ctk.CTkButton(self.add_input_right,text="Select Image",
                                                     command=lambda:select_image_and_store(self),
                                                     text_color=w_f5,font=(fn_DSM,12),
                                                     width=300, height=30,
                                                     fg_color=metal_dark4,hover_color=moonphasec,
                                                     border_width=2,border_color=metal_dark4)

    self.poli_education_lbl = ctk.CTkLabel(self.add_input_right,text="Educations")
    self.poli_education = ctk.CTkTextbox(self.add_input_right, width=300, height=70,
                                         font=(fn_DSM, 12), fg_color=metal_dark5, border_width=2, text_color=w_f5)

    self.poli_biography = ctk.CTkTextbox(self.add_input_right, width=300, height=70,
                                         font=(fnM1c), fg_color=metal_dark5, border_width=2, text_color=w_f5)

    self.poli_biography_lbl = ctk.CTkLabel(self.add_input_right,
                                           text="Biography",text_color=w_f5,font=(fn_DSM,12))
    self.poli_biography = ctk.CTkTextbox(self.add_input_right, width=300, height=70,
                                         font=(fnM1c), fg_color=metal_dark5, border_width=2, text_color=w_f5)

    self.add_button_wrapper = ctk.CTkFrame(self.main_input_frame, width=main_content_width,
                                           fg_color=metal_dark3,
                                           height=80)

    # ADD BUTTON
    self.add_button = ctk.CTkButton(self.add_button_wrapper, text="Add",
                                    command=lambda: insert_politician(self),
                                    fg_color=ash_c,
                                    hover_color=moonphasec,
                                    width=200,
                                    height=40,
                                    font=(fn_DSM,15))


    # packing ================================================= ================================================= =================================================
    self.frame_title.grid_propagate(False)
    self.frame_title.pack(fill="x", padx=(10, 20), pady=(10, 5))
    self.add_poli_text.grid(row=0, column=2, pady=10, padx=5)
    self.add_poli_text_img.grid(row=0, column=1, pady=20, padx=(5,2))

    self.add_input_wrapper.grid_propagate(False)
    self.add_input_left.grid_propagate(False)
    self.add_input_right.pack_propagate(False)

    self.add_input_wrapper.pack(fill="both", expand=True, padx=(10, 20), pady=5)
    self.add_input_left.pack(side=ctk.LEFT,expand=True,fill="both")


    # input left
    self.poli_fullname.grid(row=0,column=1,pady=(20, 15),padx=20)
    self.poli_party.grid(row=1,column=1,pady=15,padx=20)
    self.position_frame.grid(row=2,column=1,pady=15,padx=20)
    self.position_frame.pack_propagate(False)
    self.poli_position.pack(side=ctk.LEFT,expand=True,fill="both")
    self.poli_choose_position.pack(side=ctk.LEFT,padx=(5,0))
    self.poli_exp_years.grid(row=3,column=1,pady=15,padx=20)
    self.poli_state.grid(row=4,column=1,pady=15,padx=20)


    self.poli_age.grid(row=0, column=2, pady=(20, 15), padx=(70, 20))
    self.poli_birth_date.grid(row=1, column=2, pady=15, padx=(70, 20))
    self.poli_birth_place.grid(row=2, column=2, pady=15, padx=(70, 20))
    self.poli_contact_email.grid(row=3,column=2,pady=15,padx=(70,20))
    self.poli_social_media.grid(row=4, column=2, pady=15, padx=(70, 20))


    self.poli_term_frame.grid_propagate(False)
    self.poli_term_frame.pack_propagate(False)
    self.poli_term_frame.grid(row=5,column=1,pady=15,padx=20)
    self.poli_term_start_label.grid(row=0, column=1, padx=(10, 20), pady=(0,0))
    self.poli_term_end_label.grid(row=0, column=2, padx=(0, 30), pady=(0, 0))
    self.poli_term_start.grid(row=1, column=1, padx=(15, 5), pady=(0, 10))
    self.poli_term_end.grid(row=1, column=2, padx=(10, 5), pady=(0, 10))
    self.poli_website.grid(row=6,column=1,pady=15,padx=20)

    self.poli_stance_frame.pack_propagate(False)
    self.poli_stance_frame.grid(row=5,column=2,pady=0,padx=(70,20))
    self.poli_stances_lbl.pack(pady=0,padx=0,anchor="nw")
    self.poli_stances.pack(pady=0,padx=0,anchor="nw")
    self.poli_achievements.grid(row=6,column=2,pady=15,padx=(70,20))




    # input right
    self.poli_image_frame.pack_propagate(False)
    self.poli_image_frame.pack(pady=(20,10))
    self.poli_image_holder.pack(padx=20,pady=25)
    self.poli_profile_image_button.pack(padx=10,pady=10)

    self.poli_education_lbl.pack()
    self.poli_education.pack(pady=(0,5))
    self.poli_biography_lbl.pack()
    self.poli_biography.pack(pady=(0,15))


    self.add_input_right.pack(side=ctk.LEFT,expand=True,fill="both")
    self.add_button_wrapper.pack_propagate(False)
    self.add_button_wrapper.pack(fill="x", padx=(10, 20), pady=(5, 30))

    self.add_button.pack(pady=20)

    print("Show add")









def show_edit(self):

    for widget in self.poli_header_left.winfo_children():
        widget.destroy()

    self.add_poli = ctk.CTkButton(self.poli_header_left, text="Add", command=lambda: show_add(self),
                                  text_color=w_f5,
                                  fg_color=metal_dark1, hover_color=ash_c)
    self.edit_poli = ctk.CTkButton(self.poli_header_left, text="Edit", command=lambda: show_edit(self),
                                  text_color=w_f5,
                                  fg_color=metal_dark1,hover_color=w_blue_white,
                                   border_color="gray",border_width=1)

    self.add_poli.grid(row=0, column=1, padx=15, pady=10)
    self.edit_poli.grid(row=0, column=2, padx=15, pady=10)

    for widget in self.main_input_frame.winfo_children():
        widget.destroy()

    # IMAGES ============= ============= ============== ================ ============== ==============
    self.edit_image = ctk.CTkImage(
        light_image=Image.open("Icons/add-fill.png"), dark_image=Image.open("Icons/add-fill.png"),
        size=imgszb)
    # =========== ============ ==============  ============== =============== ===========  ============


    self.frame_title = ctk.CTkFrame(self.main_input_frame, height=50, fg_color=metal_dark5)

    self.edit_poli_text = ctk.CTkLabel(self.frame_title , text="Edit Politicians", text_color=w_f5,
                                      font=(fnM2))
    self.edit_poli_text_img = ctk.CTkLabel(self.frame_title , text="", image=self.add_image)

    self.edit_input_wrapper = ctk.CTkFrame(self.main_input_frame, width=main_content_width,
                                          fg_color=metal_dark5)

    self.edit_input_left = ctk.CTkFrame(self.edit_input_wrapper, fg_color=metal_dark5,
                                       width=700, height=490)
    self.edit_input_right = ctk.CTkFrame(self.edit_input_wrapper, fg_color=metal_dark5,
                                         width=300, height=490)
    



    # ENTRY LEFT ================================================= =================================================
    self.poli_fullname = ctk.CTkEntry(self.edit_input_left, width=300, height=30,
                                      font=(fnM1c), placeholder_text="Full Name",
                                      text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_age = ctk.CTkEntry(self.edit_input_left, width=300, height=30, font=(fnM1c),
                                 placeholder_text="Age",
                                 text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_party = ctk.CTkEntry(self.edit_input_left, width=300, height=30,
                                   font=(fnM1c), placeholder_text="Party",
                                   text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_birth_date = ctk.CTkEntry(self.edit_input_left, width=300, height=30, font=(fnM1c),
                                        placeholder_text="Birth Date",
                                        text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_position = ctk.CTkEntry(self.edit_input_left, width=300, height=30,
                                      font=(fnM1c), placeholder_text="Position",
                                      text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_birth_place = ctk.CTkEntry(self.edit_input_left, width=300, height=30, font=(fnM1c),
                                         placeholder_text="Birth Place",
                                         text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_exp_years = ctk.CTkEntry(self.edit_input_left, width=300, height=30,
                                       font=(fnM1c), placeholder_text="Experience Years",
                                       text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_contact_email = ctk.CTkEntry(self.edit_input_left, width=300, height=30,
                                           font=(fnM1c), placeholder_text="Contact Email",
                                           text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_state = ctk.CTkEntry(self.edit_input_left, width=300, height=30,
                                   font=(fnM1c), placeholder_text="State",
                                   text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_social_media = ctk.CTkEntry(self.edit_input_left, width=300, height=30,
                                          font=(fnM1c), placeholder_text="Social Media",
                                          text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_term_frame = ctk.CTkFrame(self.edit_input_left, width=300, height=70, fg_color=metal_dark3)

    self.poli_term_start_label = ctk.CTkLabel(self.poli_term_frame, text="Term Start",
                                              font=(fnM1b), text_color=w_main_white)
    self.poli_term_end_label = ctk.CTkLabel(self.poli_term_frame, text="Term End",
                                            font=(fnM1b), text_color=w_main_white)

    self.poli_term_start = ctk.CTkEntry(self.poli_term_frame, width=100, placeholder_text="[YYYY-MM-DD]",
                                        text_color=w_f5, fg_color=metal_dark5, border_width=2)
    self.poli_term_end = ctk.CTkEntry(self.poli_term_frame, width=100, placeholder_text="[YYYY-MM-DD]",
                                      text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_stance_frame = ctk.CTkFrame(self.edit_input_left, width=300, height=70, fg_color=metal_dark5)
    self.poli_stances_lbl = ctk.CTkLabel(self.poli_stance_frame, text="Stances", text_color=w_f5, font=(fn_DSM, 12))
    self.poli_stances = ctk.CTkTextbox(self.poli_stance_frame, width=300, height=50,
                                       font=(fnM1c),
                                       text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_website = ctk.CTkEntry(self.edit_input_left, width=300, height=30,
                                     font=(fnM1c), placeholder_text="Website",
                                     text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.poli_achievements = ctk.CTkEntry(self.edit_input_left, width=300, height=30,
                                          font=(fnM1c), placeholder_text='Achievements',
                                          text_color=w_f5, fg_color=metal_dark5, border_width=2)


 

    # ENTRY RIGHT =================================================  ============================
    self.poli_profile_image_path = None
    self.poli_profile_image_data = None

    def select_image_and_store(self):

        filetypes = [("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
        file_path = filedialog.askopenfilename(title="Select Image", filetypes=filetypes)

        if file_path:
            self.poli_profile_image_path = file_path

            with open(file_path, "rb") as image_file:
                self.poli_profile_image_data = image_file.read()

            # Load and display image
            pil_image = Image.open(file_path)
            pil_image = pil_image.resize((150, 150))
            ctk_image = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(150, 150))

            self.poli_ctk_image = ctk_image
            self.poli_profile_image_button.configure(text="Image Selected")
            self.poli_image_holder.configure(image=ctk_image, text="")

            print(f"Image path stored: {file_path}")

        else:

            self.poli_profile_image_data = None
            self.poli_profile_image_path = None
            print("No file selected.")


    self.poli_image_frame = ctk.CTkFrame(self.edit_input_right, fg_color=metal_dark3, height=200, width=300)
    self.poli_image_holder = ctk.CTkButton(self.poli_image_frame, text="",
                                           fg_color=metal_dark3, hover_color=metal_dark3,
                                           height=150, width=200)

    self.poli_profile_image_button = ctk.CTkButton(self.edit_input_right, text="Select Image",
                                                   command=lambda: select_image_and_store(self),
                                                   text_color=w_f5,
                                                   width=300, height=30,
                                                   fg_color=metal_dark4, hover_color=moonphasec,
                                                   border_width=2, border_color=metal_dark4)

    self.poli_education_lbl = ctk.CTkLabel(self.edit_input_right, text="Educations")
    self.poli_education = ctk.CTkTextbox(self.edit_input_right,
                                         width=300, height=70, fg_color=metal_dark5, border_width=2, font=(fn_DSM, 12))

    self.poli_biography_lbl = ctk.CTkLabel(self.edit_input_right, text="Biography", text_color=w_f5, font=(fn_DSM, 12))
    self.poli_biography = ctk.CTkTextbox(self.edit_input_right, width=300, height=70,
                                         font=(fnM1c),
                                         text_color=w_f5, fg_color=metal_dark5, border_width=2)

    self.edit_button_wrapper = ctk.CTkFrame(self.main_input_frame, width=main_content_width,
                                           fg_color=metal_dark3,
                                           height=80)

    # ADD BUTTON
    self.edit_button = ctk.CTkButton(self.edit_button_wrapper, text="Update",
                                    command=lambda: update_politicians(self),
                                    fg_color=ash_c,
                                    hover_color=moonphasec,
                                    width=200,
                                    height=40,
                                    font=(fn_DSM, 15))

    def paste_poli_data(self):

        selected_id = self.selected_poli_id

        # Ensure selected_id is an int
        if isinstance(selected_id, list):
            if not selected_id:
                print("No ID selected")
                return
            selected_id = selected_id[0]
        try:
            selected_id = int(selected_id)
        except ValueError:
            print("Invalid ID format")
            return

        data = get_politician_by_id(selected_id)
        print(f"Selected poli_id: {selected_id} — Type: {type(selected_id)}")

        if not data:
            print(f"No data found for ID {selected_id}")
            return

        def display_image_from_bytes(self, image_bytes):
            try:
                image = Image.open(io.BytesIO(image_bytes))
                image = image.resize((150, 150))

                poli_image = ctk.CTkImage(light_image=image, dark_image=image, size=(150, 150))
                self.poli_ctk_image = poli_image

                self.poli_image_holder.configure(image=poli_image, text="")
                self.image_set = True
            except Exception as e:

                default_profile_image = ctk.CTkImage(light_image=Image.open("Images/Default_User_Profile.png"),
                                                     dark_image=Image.open("Images/Default_User_Profile.png"),
                                                     size=(150, 150))

                self.poli_image_holder.configure(image=default_profile_image, text="")
                print("Failed to load image:", e)





        self.poli_fullname.insert(0,data[1])
        self.poli_age.insert(0, data[16])
        self.poli_party.insert(0, data[2])
        self.poli_birth_date.insert(0, data[17])
        self.poli_position.insert(0,data[3])
        self.poli_birth_place.insert(0, data[18])
        self.poli_exp_years.insert(0,data[7])
        self.poli_state.insert(0, data[4])
        self.poli_term_start.insert(0,data[5])
        self.poli_term_end.insert(0,data[6])
        self.poli_website.insert(0,data[9])
        self.poli_achievements.insert(0,data[20])
        self.poli_contact_email.insert(0, data[10])
        self.poli_social_media.insert(0, data[11])
        self.poli_stances.insert("0.0", data[14])
        self.poli_biography.insert("0.0", data[12])
        self.poli_education.insert("0.0", data[19])

        display_image_from_bytes(self, image_bytes=data[8])
        self.selected_cleaned_id = selected_id



    paste_poli_data(self)











    # packing ================================================= ================================================= =================================================
    self.frame_title.grid_propagate(False)
    self.frame_title.pack(fill="x", padx=(10, 20), pady=(10, 5))
    self.edit_poli_text.grid(row=0, column=2, pady=10, padx=5)
    self.edit_poli_text_img.grid(row=0, column=1, pady=20, padx=(5, 2))

    self.edit_input_wrapper.pack_propagate(False)
    self.edit_input_left.grid_propagate(False)
    self.edit_input_right.pack_propagate(False)

    self.edit_input_wrapper.pack(fill="both", expand=True, padx=(10, 20), pady=5)
    self.edit_input_left.pack(side=ctk.LEFT,expand=True,fill="both")




    # INPUTS
    # input left
    self.poli_fullname.grid(row=0, column=1, pady=(20, 15), padx=10)
    self.poli_party.grid(row=1, column=1, pady=15, padx=10)
    self.poli_position.grid(row=2, column=1, pady=15, padx=10)
    self.poli_exp_years.grid(row=3, column=1, pady=15, padx=10)
    self.poli_state.grid(row=4, column=1, pady=15, padx=10)
    self.poli_age.grid(row=0, column=2, pady=(20, 15), padx=(70, 10))
    self.poli_birth_date.grid(row=1, column=2, pady=15, padx=(70, 10))
    self.poli_birth_place.grid(row=2, column=2, pady=15, padx=(70, 10))
    self.poli_contact_email.grid(row=3, column=2, pady=15, padx=(70, 10))
    self.poli_social_media.grid(row=4, column=2, pady=15, padx=(70, 10))


    self.poli_term_frame.grid_propagate(False)
    self.poli_term_frame.pack_propagate(False)

    self.poli_term_frame.grid(row=5, column=1, pady=15, padx=10)

    self.poli_term_start_label.grid(row=0, column=1, padx=(10, 20), pady=(0, 0))
    self.poli_term_end_label.grid(row=0, column=2, padx=(0, 30), pady=(0, 0))

    self.poli_term_start.grid(row=1, column=1, padx=(15, 5), pady=(0, 10))
    self.poli_term_end.grid(row=1, column=2, padx=(10, 5), pady=(0, 10))

    self.poli_website.grid(row=6, column=1, pady=15, padx=10)

    self.poli_stance_frame.pack_propagate(False)
    self.poli_stance_frame.grid(row=5, column=2, pady=15, padx=(70, 10))
    self.poli_stances_lbl.pack(anchor="nw")
    self.poli_stances.pack(anchor="nw")

    self.poli_achievements.grid(row=6,column=2,padx=(70, 10))


    # input right
    self.poli_image_frame.pack_propagate(False)
    self.poli_image_frame.pack(pady=(20, 10))
    self.poli_image_holder.pack(padx=20, pady=25)
    self.poli_profile_image_button.pack(padx=10, pady=10)

    self.poli_education_lbl.pack()
    self.poli_education.pack(pady=(0, 5))
    self.poli_biography_lbl.pack()
    self.poli_biography.pack(pady=(0, 15))

    self.edit_input_right.pack(side=ctk.LEFT,expand=True,fill="both")

    self.edit_button_wrapper.pack_propagate(False)
    self.edit_button_wrapper.pack(fill="x", padx=(10, 20), pady=(5, 30))

    self.edit_button.pack(pady=20)










def show_delete(self):

    for widget in self.poli_header_left.winfo_children():
        widget.destroy()

    self.add_poli = ctk.CTkButton(self.poli_header_left, text="Add", command=lambda: show_add(self),
                                  text_color=w_f5,font=(fn_DSM,12),
                                  fg_color=metal_dark1, hover_color=ash_c)
    self.delete_poli = ctk.CTkButton(self.poli_header_left, text="Delete", command=lambda: show_delete(self),
                                   text_color=w_f5,font=(fn_DSM,12),
                                   fg_color=metal_dark1, hover_color=ash_c,
                                   border_color="gray",border_width=1)

    self.add_poli.grid(row=0, column=1, padx=15, pady=10)
    self.delete_poli.grid(row=0, column=2, padx=15, pady=10)

    for widget in self.main_input_frame.winfo_children():
        widget.destroy()


    # IMAGES ============= ============= ============== ================ ============== ==============
    self.delete_image = ctk.CTkImage(
        light_image=Image.open("Icons/add-fill.png"), dark_image=Image.open("Icons/add-fill.png"),
        size=imgszb)
    # =========== ============ ==============  ============== =============== ===========  ============

    self.frame_title = ctk.CTkFrame(self.main_input_frame, height=50, fg_color=metal_dark5)

    self.delete_poli_text = ctk.CTkLabel(self.frame_title , text="Delete Politicians", text_color=w_f5,
                                      font=(fnM2))
    self.delete_poli_text_img = ctk.CTkLabel(self.frame_title , text="", image=self.delete_image)

    self.delete_input_wrapper = ctk.CTkFrame(self.main_input_frame, width=main_content_width,
                                          fg_color=metal_dark5)

    # ENTRY RIGHT =================================================  ================================================= =================================================


    self.poli_image_frame = ctk.CTkFrame(   self.delete_input_wrapper ,fg_color=metal_dark3,height=200,width=300)
    self.poli_image_holder = ctk.CTkButton(self.poli_image_frame,text="",
                                           fg_color=metal_dark3,hover_color=metal_dark3,
                                           height=150,width=200)

    # ENTRY LEFT ================================================= =================================================

    self.delete_prompt_frame = ctk.CTkFrame(self.delete_input_wrapper,height=50,fg_color=metal_dark5)
    self.poli_delete_prompt = ctk.CTkLabel(    self.delete_prompt_frame,
                                           text="Do You Want To Delete: ", font=(fn_DSM,24), text_color=w_f5)
    self.poli_fullname_prompt = ctk.CTkLabel( self.delete_prompt_frame,
                                             text="",font=(fn_DSM,24),text_color=sgn_danger)


    self.delete_button_wrapper = ctk.CTkFrame(self.main_input_frame, width=main_content_width,
                                           fg_color=metal_dark3,
                                           height=80)

    # DELETE BUTTON
    self.delete_button = ctk.CTkButton(self.delete_button_wrapper, text="Delete",
                                    command=lambda: delete_politiicians(poli_id=self.selected_cleaned_id),
                                    fg_color=ash_c,
                                    hover_color=moonphasec,
                                    width=200,
                                    height=40,
                                    font=(fn_DSM,15))

    def paste_poli_data(self):

        selected_id = self.selected_poli_id

        # Ensure selected_id is an int
        if isinstance(selected_id, list):
            if not selected_id:
                print("No ID selected")
                return
            selected_id = selected_id[0]
        try:
            selected_id = int(selected_id)
        except ValueError:
            print("Invalid ID format")
            return

        data = get_politician_by_id(selected_id)
        print(f"Selected poli_id: {selected_id} — Type: {type(selected_id)}")

        if not data:
            print(f"No data found for ID {selected_id}")
            return

        def display_image_from_bytes(self, image_bytes):
            try:
                image = Image.open(io.BytesIO(image_bytes))
                image = image.resize((150, 150))

                poli_image = ctk.CTkImage(light_image=image, dark_image=image, size=(150, 150))
                self.poli_ctk_image = poli_image

                self.poli_image_holder.configure(image=poli_image, text="")
                self.image_set = True
            except Exception as e:
                print("Failed to load image:", e)

        self.poli_fullname_prompt.configure(text=f"{data[1]} ?")
        display_image_from_bytes(self, image_bytes=data[8])

        self.selected_cleaned_id = selected_id

    paste_poli_data(self)




    # packing ================================================= ================================================= =================================================
    self.frame_title.grid_propagate(False)
    self.frame_title.pack(fill="x", padx=(10, 20), pady=(10, 5))
    self.delete_poli_text.grid(row=0, column=2, pady=10, padx=5)
    self.delete_poli_text_img.grid(row=0, column=1, pady=20, padx=(5,2))

    self.delete_input_wrapper.pack_propagate(False)
    self.delete_input_wrapper.pack(fill="both", expand=True, padx=(10, 20), pady=5)


    # INPUTS
    self.poli_image_frame.pack_propagate(False)
    self.poli_image_frame.pack(pady=(0))
    self.poli_image_holder.pack(padx=20,pady=25)

    self.delete_prompt_frame.pack(pady=(40,0))
    self.poli_delete_prompt.pack(side=ctk.LEFT)
    self.poli_fullname_prompt.pack(side=ctk.LEFT)


    self.delete_button_wrapper.pack_propagate(False)
    self.delete_button_wrapper.pack(fill="x", padx=(10, 20), pady=(5, 30))

    self.delete_button.pack(pady=20)


    print("Show Delete")










