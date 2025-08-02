import os
from __init__ import *
import tkinter as tk

import customtkinter as ctk


class MAIN(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("LOGIN")
        self.geometry("500x500")




if __name__ == "__main__":
    m = MAIN()
    m.mainloop() 
        