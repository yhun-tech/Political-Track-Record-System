import customtkinter as ctk
from manage_politicians_ux import *


def open_manage_politicians(parent,userdata):
    from manage_politicians import Politicians
    global pol
    pol = Politicians(userdata,poli_id=None)
    pol.grab_set()
    print("Manage Politicians Opened")

    parent.withdraw()


def open_edit_politicians(self, user_data, poli_id):
    from manage_politicians import Politicians
    global pol

    pol = Politicians(user_data, poli_id)
    pol.grab_set()

    pol.selected_poli_id = poli_id
    show_edit(pol)

    print("Edit Politicians Opened")
    self.withdraw()




def open_delete_politicians(self, user_data, poli_id):
    from manage_politicians import Politicians
    global pol

    pol = Politicians(user_data,poli_id)
    pol.grab_set()

    pol.selected_poli_id = poli_id
    show_delete(pol)

    print("Delete Politicians Opened")
    self.withdraw()

