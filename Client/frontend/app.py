import traceback
import customtkinter as ctk
import json
import pywinstyles
from Client.frontend.views.connection_view import ConnectionView
from Client.frontend.widgets.error_popup import ErrorPopup
from Client.frontend.widgets.styles import Fonts, Colours
from Client.frontend.widgets.sidebar import Sidebar
from Client.frontend.widgets.splashscreen import Splashscreen
from Client.frontend.views.assignment_editor import AssignmentEditor
from Client.frontend.widgets.assignment_picker import AssignmentPicker
from Client.frontend.widgets.review_picker import ReviewPicker
import Client.backend.logger as logger

log=logger.get_main_logger()

class App(ctk.CTk):
    def __init__(self):
        ctk.CTk.__init__(self)

        self.fonts = Fonts()
        self.colours = Colours()

        splashscreen=Splashscreen()

        self.withdraw() # immediately force the WM to forget the app while we initialise

        splashscreen.set_progress(10)
        
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.minsize(self.winfo_screenwidth()//2, self.winfo_screenheight()//2)
        splashscreen.set_progress(20)

        pywinstyles.change_header_color(self, "#c04f15")
        pywinstyles.change_border_color(self, "#80350e")
        self.title("RUSH")
        self.iconbitmap("data/app_data/static/assets/RUSH_icon.ico")
        ctk.set_default_color_theme("data/app_data/static/assets/RUSH_theme.json")
        splashscreen.set_progress(30)

        self.sidebar=Sidebar(self)
        self.sidebar.pack()
        splashscreen.set_progress(40)

        self.sidebar.add_view("View",)
        splashscreen.set_progress(42)
        self.sidebar.add_view("Edit","data/app_data/static/assets/edit.png")
        splashscreen.set_progress(44)
        self.sidebar.add_view("Review","data/app_data/static/assets/file.png")
        splashscreen.set_progress(46)
        self.sidebar.add_view("Server","data/app_data/static/assets/server.png")
        splashscreen.set_progress(48)
        self.sidebar.add_view("Settings","data/app_data/static/assets/settings.png")
        splashscreen.set_progress(50)



        with open("data/app_data/dynamic/win_quit.json","r") as file:
            win_data = json.load(file)
            self.geometry(f"{win_data["size"]["width"]}x{win_data["size"]["height"]}+{win_data["position"]["x"]}+{win_data["position"]["y"]}")
            if win_data["maximised"]:
                self.state("zoomed")
        splashscreen.set_progress(55)

        self.bind("<Configure>",self.configure_event_handler)

        self.assignment_picker=AssignmentPicker(self.sidebar.get_frame("View"),height=50)
        self.assignment_picker.pack(fill="x",padx=10,pady=5)
        splashscreen.set_progress(60)

        self.assignment_editor=AssignmentEditor(self.sidebar.get_frame("Edit"))
        self.assignment_editor.pack(fill="both", expand=True, padx=5, pady=5)
        splashscreen.set_progress(70)

        self.review_picker=ReviewPicker(self.sidebar.get_frame("Review"),height=50)
        self.review_picker.pack(fill="x", padx=10, pady=5)
        splashscreen.set_progress(80)

        self.connection_view=ConnectionView(self.sidebar.get_frame("Server"))
        self.connection_view.pack(fill="both", expand=True, padx=5, pady=5)
        splashscreen.set_progress(90)

        self.launch_admin_util_button=ctk.CTkButton(self.sidebar.get_frame("Settings"),text="Launch Admin Util",command=self.open_admin_util)
        self.launch_admin_util_button.pack(fill="x",padx=10,pady=5)
        splashscreen.set_progress(100)

        self.deiconify()  # Show the window. Everything essential should be init'd before this.
        splashscreen.destroy()

    def close(self):
        log.info("closing")
        maximised=self.state()=="zoomed"
        if maximised:
            self.state("normal")
        with open("data/app_data/dynamic/win_quit.json","w") as file:
            win_data = {
                  "size":
                      {"width": int((self.winfo_width()/3)*2),
                       "height": int((self.winfo_height()/3)*2)},
                  "position":
                      {"x": self.winfo_x(),
                       "y": self.winfo_y()},
                  "maximised":maximised
                }
            json.dump(win_data,file)

        self.destroy()

    def report_callback_exception(self, exc, val, tb):
        log.error(traceback.format_exc())
        ErrorPopup(traceback.format_exc(),self)

    def configure_event_handler(self, event):
        if self.winfo_width()<((self.winfo_screenwidth()//15)*14) and not self.sidebar.collapsed:
            self.sidebar.collapse()

    def open_admin_util(self):
        from Client.backend.admin_util import AdminUtil
        AdminUtil()

def run():
    app = App()
    app.mainloop()
