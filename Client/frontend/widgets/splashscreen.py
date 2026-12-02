import customtkinter as ctk
import tkinter as tk
from PIL import Image
from Client.frontend.widgets.styles import Fonts,Colours,Icons

class Splashscreen(ctk.CTkToplevel):
    def __init__(self):
        self.fonts = Fonts()
        self.colours = Colours()
        self.icons=Icons()
        ctk.CTkToplevel.__init__(self,fg_color="#481D08")

        self.geometry(
            f"600x300+{((self.winfo_screenwidth() - self.winfo_width()) // 2)
            }+{
            ((self.winfo_screenheight() - self.winfo_height()) // 2)}")

        self.overrideredirect(True)

        ctk.CTkLabel(self, text="",
                     image=ctk.CTkImage(Image.open("data/app_data/static/assets/RUSH_logo.png"), size=(500, 100))).pack(
            fill="both", pady=50)

        self.loading_progress = tk.DoubleVar(value=0)

        ctk.CTkProgressBar(self, variable=self.loading_progress, width=500,
                           progress_color=self.colours.primary).pack(padx=10, pady=5)

        self.status_label = (ctk.CTkLabel(self, text="Loading...", text_color=self.colours.secondary,
                                          font=self.fonts.get_font("Bold", 20, True, True)))
        self.status_label.pack()

        self.deiconify()
        self.attributes("-topmost", True)

    def set_progress(self,percentage):
        decimal=percentage/100
        self.loading_progress.set(decimal)
        self.update()
