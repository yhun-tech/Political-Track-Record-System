from PIL import  Image
import customtkinter as ctk
from tkinter import *
import io
from tkinter import filedialog



from __init__ import *
from manage_users_model import *




clicked_profile = False

def toggle_edit_profile(self):
    if self.clicked_profile:
        self.clicked_profile = False
        self.admin_profile.configure(fg_color=metal_dark5)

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


# set_admin_pfp(self, image_bytes=self.user_profile_pic)
