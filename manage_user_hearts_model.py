
from tkinter import messagebox
from database import *
import customtkinter as ctk
from PIL import Image



def heart_politicians(user_id, poli_id):

    try:
        conn = connect_db()
        curr = conn.cursor()

        curr.execute(
            "INSERT IGNORE INTO user_hearts (user_id, poli_id) VALUES (%s, %s)",
            (user_id, poli_id)
        )

        conn.commit()
        conn.close()


    except Exception as e:
        messagebox.showerror("Error", f"Error Inserting User Heart: {e}")


def unheart_politicians(user_id,poli_id):

    print("POLITICIANS UNHEART")

    try:

        conn = connect_db()
        curr = conn.cursor()

        curr.execute("DELETE FROM user_hearts WHERE user_id = %s AND poli_id = %s",(user_id, poli_id))

        conn.commit()
        conn.close()

    except Exception as e:
        messagebox.showerror("Error",f"Error Deleting User Hearts {e}")




def select_user_hearts(user_id):

    try:
        conn = connect_db()
        curr = conn.cursor()

        query = """
                  SELECT p.*, uh.created_at
                  FROM user_hearts uh
                  JOIN politicians p ON uh.poli_id = p.id
                  WHERE uh.user_id = %s;
              """
        curr.execute(query, (user_id,))
        rows = curr.fetchall()
        conn.close()
        return rows

    except Exception as e:
        messagebox.showerror("Error", f"Error Selecting User Hearts -- {e}")
        return []




def unheart_politicians_list(user_id, poli_id,feed_input_title_icon):

    print("POLITICIANS UNHEART")

    try:

        conn = connect_db()
        curr = conn.cursor()

        curr.execute("DELETE FROM user_hearts WHERE user_id = %s AND poli_id = %s", (user_id, poli_id))

        conn.commit()
        conn.close()

        feed_input_title_icon_img_line = ctk.CTkImage(dark_image=Image.open("Icons/heart-line.png"),
                                                           light_image=Image.open("Icons/heart-line.png"),
                                                           size=(45, 45))

        feed_input_title_icon.configure(image=feed_input_title_icon_img_line)
        messagebox.showinfo("Success", f"Politician Remove From Favorites")

    except Exception as e:
        messagebox.showerror("Error", f"Error Deleting User Hearts {e}")



def is_politician_hearted(user_id, poli_id):

    conn = connect_db()
    curr = conn.cursor()
    curr.execute("SELECT 1 FROM user_hearts WHERE user_id = %s AND poli_id = %s", (user_id, poli_id))
    result = curr.fetchone()
    conn.close()

    return result is not None
