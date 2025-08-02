import os
import sys
import subprocess


def open_dashboard(parent,user_data):
    from admin import Dashboard
    db = Dashboard(user_data)
    db.grab_set()
    parent.withdraw()

def open_feed(parent,user_data):
    from feed import Feed
    global feed
    feed = Feed(user_data)
    feed.grab_set()

    parent.withdraw()


def open_hearts(parent,user_data):
    from feed_hearts import Hearts
    global feed_hearts
    feed_hearts = Hearts(user_data)
    parent.withdraw()

def open_post_poli_window(parent, poli_id):
    from post_politiican_template import Deploy_Poli
    global post_poli

    post_poli = Deploy_Poli(parent, poli_id=poli_id)
    post_poli.grab_set()




def exit_post_poli_window(parent):
    global post_poli
    post_poli.destroy()






def open_manage_politicians(parent, user_data):
    from manage_politicians import Politicians
    global pol

    # Open a fresh window
    pol = Politicians(user_data, poli_id=None)
    pol.grab_set()
    parent.withdraw()


def open_manage_users(parent,user_data):
    from manage_users import Users
    users = Users(user_data)
    users.grab_set()
    parent.withdraw()



def exit_workplace(parent):
    from index import Index
    try:
        parent.destroy()
    except:
        pass

    new_login = Index()
    new_login.mainloop()


def open_login(parent):
    from index import Index
    global i
    i = Index()
    parent.withdraw()
    i.grab_set()