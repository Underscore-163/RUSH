import os
from tkinter import messagebox
import customtkinter as ctk
import tkinter.filedialog as filedialog
from Client.frontend.widgets.styles import Fonts
from Client.frontend.views.review_view import ReviewViewer

class ReviewPicker(ctk.CTkButton):
    def __init__(self,master,**kwargs):
        self.master=master
        self.fonts=Fonts()
        ctk.CTkButton.__init__(self,
                               self.master,
                               command=self.open_review,
                               text="Choose Review Package",
                               font=self.fonts.get_font(font="Medium",size=30,bold=True),
                               **kwargs)
        self.viewer=ReviewViewer(self.master,"data/app_data/static/Select Review.rev")

    def open_review(self):
        filepath=filedialog.askopenfilename(defaultextension=".rev",
                                            initialdir=(os.getcwd()+"\\data\\user_data\\reviews"),
                                            filetypes=[("Review Packages",".rev"),
                                                       ("All Files","*.*")])
        try:
            self.viewer.pack_forget()
            self.viewer=ReviewViewer(self.master,filepath)
            self.viewer.pack(fill="both",expand=True)
        except TypeError as e:
            messagebox.showwarning("Invalid Review File",str(e))

