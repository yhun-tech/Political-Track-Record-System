from database import *
import tkinter
from tkinter import  messagebox,END
import datetime
from manage_politicians_model import *



from admin_contr import *

def clear_sgn_user_input(self):

    self.my_sgn_full_name.delete(0,END)
    self.my_sgn_username.delete(0,END)
    self.my_sgn_password.delete(0,END)


def insert_users(self):

    fullname =  self.my_sgn_full_name.get()
    username =  self.my_sgn_username.get()
    password =  self.my_sgn_password.get()

    string_fields = [fullname,username,password]

    if any(field == "" for field in string_fields):
        messagebox.showwarning("Input Error", "Please fill in all the fields before submitting.")
        return True

    data = (fullname, username, password)

    try:

        conn = connect_db()
        cur = conn.cursor()



        # Check if username already exists
        cur.execute("SELECT users_id FROM users WHERE username = %s", (username,))
        existing_user = cur.fetchone()

        if existing_user:
            messagebox.showerror("Error", "Username already exists. Please choose a different one.")
            conn.close()
            return


        cur.execute("""
                   INSERT INTO users (
                       fullname, username,  password_hash
                   ) VALUES (%s, %s, %s)""", data)

        # Commit the transaction
        conn.commit()
        conn.close()

        # SUCCESS
        messagebox.showinfo("Success", "Sign Up Sucesssfully!")

        clear_sgn_user_input(self)

    except Exception as e:
        messagebox.showerror("Error", f"Sign Up Unsuccessfull: {str(e)}")


def select_users():

    try:

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("SELECT * FROM users")
        rows = cur.fetchall()
        conn.close()

        return rows

    except Exception as e:
        messagebox.showerror("Error","Error Selecting Users")
        return []





def select_users_by_id(user_id):

    try:

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE users_id = %s",(user_id,))
        rows = cur.fetchall()

        conn.close()


        return rows



    except Exception as e:
        messagebox.showerror("Error",f"Error Selecting Users By Id {e}")
        return []






def update_users(self):

    print("User Id:", self.user_id)

    fullname = self.profile_fullname.get()
    email = self.profile_email.get()
    password_hash = self.profile_password.get()
    username = self.profile_username.get()


    string_fields = [fullname, password_hash, username]

    if any(field.strip == "" for field in string_fields):
        messagebox.showwarning("Empty Fields", "Please fill in all the fields before submitting")
        return

    try:
        with open(self.user_profile_image_path, 'rb' ) as f:
                profile_image = f.read()

    except Exception :
        messagebox.showwarning("Empty Input", f"Please Select A Profile Picture:")
        return

    data = [fullname,email,password_hash,username,profile_image,self.user_id]

    try:

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("""
                    UPDATE users
                    SET fullname = %s,
                    email = %s,
                    password_hash = %s,
                    username = %s,
                    profile_picture = %s
                    WHERE users_id = %s """, data)

        conn.commit()
        conn.close()

        messagebox.showinfo("Success",f"Successfully Updated Your Profile, Re-login To See The Changes")

    except Exception as e:
        messagebox.showerror("Error",f"Error Updating Your Profile: {e}")









def update_general_users(self):

    print("User Id:", self.user_id)

    fullname = self.profile_fullname.get()
    email = self.profile_email.get()
    password_hash = self.profile_password.get()
    username = self.profile_username.get()

    string_fields = [fullname, password_hash, username]

    if any(field.strip == "" for field in string_fields):
        messagebox.showwarning("Empty Fields", "Please fill in all the fields before submitting")
        return

    try:
        with open(self.user_profile_image_path, 'rb') as f:
            profile_image = f.read()

    except Exception:
        messagebox.showwarning("Empty Input", f"Please Select A Profile Picture:")
        return

    data = [fullname, email, password_hash, username, profile_image, self.user_id]

    try:

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("""
                     UPDATE users
                     SET fullname = %s,
                     email = %s,
                     password_hash = %s,
                     username = %s,
                     profile_picture = %s
                     WHERE users_id = %s """, data)

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", f"User Updated Successfully")

    except Exception as e:
        messagebox.showerror("Error", f"Error Updating Users: {e}")




def select_users_by_username_password(username, password):

    try:
        conn = connect_db()
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE username = %s AND password_hash = %s", (username, password))
        rows = cur.fetchall()
        conn.close()
        return rows

    except Exception as e:
        messagebox.showerror("Error", f"Error Selecting Credentials: {e}")
        return []



def check_login_cred(username_entry, password_entry, parent):

    username = username_entry.get()
    password = password_entry.get()

    if not username or not password:
        messagebox.showwarning("Empty Fields", "Input All Credentials To Login")
        return

    user_credentials = select_users_by_username_password(username, password)


    if user_credentials:
        user_data = user_credentials[0]
        role = user_data[9]

        if role == 'admin':
            messagebox.showinfo("Login Success", f"Welcome Admin {username}")
            open_dashboard(parent,user_data)
        elif role == 'user':
            messagebox.showinfo("Login Success", f"Welcome {username}")
            open_feed(parent,user_data)
        else:
            messagebox.showwarning("Unknown Role", f"Unknown role: {role}")




    else:
        messagebox.showerror("Login Failed", "Invalid username or password")



def count_users():

    try:

        conn = connect_db()
        curr = conn.cursor()

        curr.execute("SELECT COUNT(*) AS user_count FROM users")
        rows = curr.fetchone()

        conn.close()

        if rows:
            return rows[0]
        else:
            return

    except Exception as e:
        messagebox.showerror("Error",f"Error Counting Users, {e}")
        return None


def delete_users(user_id):
    try:

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("DELETE FROM users WHERE users_id = %s", (user_id,))

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", f"User Deleted Successfully")

    except Exception as e:
        messagebox.showerror("Error", f"Error Deleting Users: {e}")



