from tkinter import messagebox, END
from database import *
from datetime import datetime
from error_handler import *


def clear_poli_input(self):


    self.poli_fullname.delete(0, END)
    self.poli_age.delete(0,END)
    self.poli_party.delete(0, END)
    self.poli_birth_date.delete(0,END)
    self.poli_position.delete(0, END)
    self.poli_birth_place.delete(0, END)
    self.poli_state.delete(0, END)
    self.poli_term_start.delete(0, END)
    self.poli_term_end.delete(0, END)
    self.poli_exp_years.delete(0, END)
    self.poli_profile_image_data = ""
    self.poli_image_holder.configure(image=None, text="")
    self.poli_profile_image_button.configure(text="Select Image")
    self.image_set = False

    self.poli_website.delete(0, END)
    self.poli_achievements.delete(0,END)
    self.poli_contact_email.delete(0, END)
    self.poli_social_media.delete(0, END)
    self.poli_stances.delete("1.0", "end")
    self.poli_biography.delete("1.0", "end")
    self.poli_education.delete("1.0", "end")



def insert_politician(self):

    fullname = self.poli_fullname.get()
    age = self.poli_age.get()
    party = self.poli_party.get()
    birthdate = self.poli_birth_date.get()
    position = self.poli_position.get()
    birthplace = self.poli_birth_place.get()
    state = self.poli_state.get()
    term_start = self.poli_term_start.get()
    term_end = self.poli_term_end.get()
    exp_years = self.poli_exp_years.get()
    website = self.poli_website.get()
    achievements = self.poli_achievements.get()
    contact_email = self.poli_contact_email.get()
    social_media = self.poli_social_media.get()

    stances = self.poli_stances.get("1.0", "end").strip()
    education = self.poli_education.get("1.0", "end").strip()
    biography = self.poli_biography.get("1.0", "end").strip()

    string_fields = [fullname, age,position,
                     exp_years]

    if any(field == "" for field in string_fields):
        messagebox.showwarning("Input Error", "Please fill in all the fields before submitting.")
        return True

    # Binary check for profile_image
    if not self.poli_profile_image_data:
        messagebox.showwarning("Missing Profile Image", "Please select a profile picture before submitting.")
        return

    # CHECK IF EXP YEARS IS NOT NUMBER
    try:
        exp_years = int(exp_years)
    except ValueError:
        messagebox.showerror("Input Error", "Experience years must be a number.")
        return

    # CHECK IF AGE IS A NOT A NUMBER
    try:
        age = int(age)
    except ValueError:
        messagebox.showerror("Input Error", "Age must be a number.")
        return


    # CHECK DATES MIS LOGIC
    try:
        birthdate = datetime.strptime(birthdate,"%Y-%m-%d")
        start_date = datetime.strptime(term_start, "%Y-%m-%d")
        end_date = datetime.strptime(term_end, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Date Format Error", "Please enter dates in YYYY-MM-DD format.")
        return


    if start_date > end_date:
        messagebox.showwarning("Date Error", "Term start date must be earlier than term end date.")
        return

    if birthdate > start_date or birthdate > end_date:
        messagebox.showwarning("Date Error", "Date of birth must be earlier than years of Political Service")
        return

    # CHECK IF THERES NOT PFP FOR POLITICANS
    if not getattr(self, 'poli_profile_image_path', None):
        messagebox.showwarning("Missing Profile Image", "Please select a profile picture before submitting.")
        return

    # Read image as bytes
    try:
        with open(self.poli_profile_image_path, 'rb') as f:
            profile_image = f.read()
    except Exception as e:
        messagebox.showerror("File Error", f"Unable to read profile image: {str(e)}")
        return


    data = (
        fullname,party, position, state, term_start, term_end,
        exp_years, profile_image, website, contact_email,
        social_media,biography,stances,age,birthdate,birthplace,education, achievements
    )


    try:

        conn = connect_db()
        cur = conn.cursor()

        # Execute the insert query with the parameters

        cur.execute("""
            INSERT INTO politicians (
                fullname,party, position, state, term_start, term_end,
                exp_years, profile_image, website, contact_email,
                social_media, biography, stances, age, birth_date, birth_place, education, achievements 
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""", data)


        # Commit the transaction
        conn.commit()
        conn.close()

        # SUCCESS
        messagebox.showinfo("Success", "Politician added successfully.")

        clear_poli_input(self)

    except Exception as e:
        messagebox.showerror("Error", f"Error Inserting Politician: {str(e)}")


def select_politicians():

    try:

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("SELECT * FROM politicians")
        rows = cur.fetchall()
        conn.close()

        return rows

    except Exception as e:
        messagebox.showerror("Error", f"Error Selecting politician: {str(e)}")
        return []



def get_politician_by_id(poli_id):

    try:
        conn = connect_db()
        cur = conn.cursor()

        cur.execute("SELECT * FROM politicians WHERE id = %s", (poli_id,))
        row = cur.fetchone()
        conn.close()

        return row

    except Exception as e:
        messagebox.showerror("Error", f"Error Selecting politician: {str(e)}")
        return None




def update_politicians(self):

    fullname = self.poli_fullname.get()
    age = self.poli_age.get()
    party = self.poli_party.get()
    birthdate = self.poli_birth_date.get()
    position = self.poli_position.get()
    birthplace = self.poli_birth_place.get()
    state = self.poli_state.get()
    term_start = self.poli_term_start.get()
    term_end = self.poli_term_end.get()
    exp_years = self.poli_exp_years.get()
    website = self.poli_website.get()
    achievements = self.poli_achievements.get()
    contact_email = self.poli_contact_email.get()
    social_media = self.poli_social_media.get()

    stances = self.poli_stances.get("1.0", "end").strip()
    education = self.poli_education.get("1.0", "end").strip()
    biography = self.poli_biography.get("1.0", "end").strip()

    string_fields = [fullname, age,position,
                     exp_years]

    if any(field.strip() == "" for field in string_fields):
        messagebox.showwarning("Input Error", "Please fill in all the fields before submitting.")
        return

    # Check if profile image path is set
    if not getattr(self, 'poli_profile_image_path', None):
        messagebox.showwarning("Missing Profile Image", "Please select a profile picture before submitting.")
        return

    # Check exp_years is an integer
    try:
        exp_years = int(exp_years)
    except ValueError:
        messagebox.showerror("Input Error", "Experience years must be a number.")
        return

    # Validate date formats
    try:
        birthdate = datetime.strptime(birthdate, "%Y-%m-%d")
        start_date = datetime.strptime(term_start, "%Y-%m-%d")
        end_date = datetime.strptime(term_end, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Date Format Error", "Please enter dates in YYYY-MM-DD format.")
        return

    # Check date logic
    if start_date > end_date:
        messagebox.showwarning("Date Error", "Term start date must be earlier than term end date.")
        return

    # Read profile image bytes
    try:
        with open(self.poli_profile_image_path, 'rb') as f:
            profile_image = f.read()
    except Exception as e:
        messagebox.showerror("File Error", f"Unable to read profile image: {str(e)}")
        return

    data = (
        fullname, age, party, birthdate, position, birthplace,state, term_start, term_end,
        exp_years, profile_image, website, achievements, contact_email,
        social_media, biography, stances, education, self.selected_poli_id
    )

    try:
        conn = connect_db()
        cur = conn.cursor()

        cur.execute("""
            UPDATE politicians
            SET fullname = %s,
                age = %s,
                party = %s,
                birth_date = %s,
                position = %s,
                birth_place = %s,
                state = %s,
                term_start = %s,
                term_end = %s,
                exp_years = %s,
                profile_image = %s,
                website = %s,
                achievements = %s,
                contact_email = %s,
                social_media = %s,
                biography = %s,
                stances = %s,
                education = %s
            WHERE id = %s
        """, data)

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Politician Updated Successfully.")


    except Exception as e:
        messagebox.showerror("Error", f"Error Updating Politician: {str(e)}")


def delete_politiicians(poli_id):

    print(f"DELETE POLITICIANS BEING CLICKED {poli_id}")

    try:
        conn = connect_db()
        curr = conn.cursor()

        curr.execute("DELETE FROM politicians WHERE id = %s", (poli_id,))

        messagebox.showinfo("Success",f" Politicians Deleted Successfully! ")

        conn.commit()
        conn.close()


    except Exception as e:

        messagebox.showerror("Error", f"Error Deleting Politicians: {str(e)}")



def count_posted_poli():

    try:

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("SELECT COUNT(*) AS politician_count FROM politicians WHERE status = 'Published' ")
        rows = cur.fetchone()

        conn.close()

        if rows:
            return rows[0]
        else:
            return

    except Exception as e:
        messagebox.showerror("Error",f"Error Counting Published Politicians, {e}")
        return None


def count_total_poli():

    try:

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("SELECT COUNT(*) AS politician_count FROM politicians")
        rows = cur.fetchone()

        if rows:
            return rows[0]
        else:
            return

    except Exception as e:
        messagebox.showerror("Error", f"Error Counting Politicians, {e}")
        return None



def update_poli_status_by_id(poli_id):

    try:
        conn = connect_db()
        curr = conn.cursor()

        curr.execute("UPDATE politicians SET status = %s WHERE id = %s", ("Published", poli_id))

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Politician Posted Successfully.")

    except Exception as e:
        messagebox.showerror("Error", f"Error Publishing Politician Status: {e}")

def draft_poli_status_by_id(poli_id):

    try:
        conn = connect_db()
        curr = conn.cursor()

        curr.execute("UPDATE politicians SET status = %s WHERE id =%s",("Draft", poli_id))

        conn.commit()
        conn.close()

        messagebox.showinfo("Success","Politician Drafted Successfully. ")

    except Exception as e:
        messagebox.showerror("Error",f"Error Drafting Politician Status: {e}")







def select_published_politician():

    try:

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("SELECT * FROM politicians WHERE status = 'published' ")
        rows = cur.fetchall()
        conn.close()

        return rows

    except Exception as e:
        messagebox.showerror("Error", f"Error Selecting politician: {str(e)}")
        return []


def filter_poli(position):

    try:

        conn = connect_db()
        curr = conn.cursor()
        query = "SELECT * FROM politicians WHERE position = %s"
        curr.execute(query,(position,))

        rows = curr.fetchall()
        return rows

    except Exception as e:
        messagebox.showerror("Error",f"Error Selecting Politicians {e}")
        return []

def select_all_positions():

    try:

        conn = connect_db()
        curr = conn.cursor()
        query = "SELECT * FROM politicians WHERE position = 1"
        curr.execute(query)

        rows = curr.fetchall()
        return rows

    except Exception as e:
        messagebox.showerror("Error",f"Error Selecting Politicians {e}")
        return []

