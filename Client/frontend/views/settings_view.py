import os
import customtkinter as ctk
import tkinter.messagebox as messagebox
import tkinter.simpledialog as simpledialog
from Client.frontend.widgets.frames import ContentFrame
from Client.frontend.widgets.styles import Colours, Fonts
from Client.frontend.widgets.sidebar import Sidebar


class SettingsView(Sidebar):
    def __init__(self,master):
        self.colours = Colours()
        self.fonts = Fonts()
        Sidebar.__init__(self,master)
        self.add_view("General")
        self.add_view("Advanced")
        self.collapse()
        self.launch_admin_util_button = ctk.CTkButton(master=self.get_frame("Advanced"), text="Launch Admin Util",
                                                      command=self.open_admin_util,
                                                      font=self.fonts.get_font("medium",size=20))
        self.launch_admin_util_button.pack(fill="x", padx=10, pady=5)

        self.danger_zone_frame=ContentFrame(master=self.get_frame("Advanced"),title="Danger Zone")
        self.danger_zone_frame.pack(fill="x",side="bottom")

        self.clear_cache_button=ctk.CTkButton(master=self.danger_zone_frame, text="Clear Cache",
                                              fg_color=self.colours.red,
                                              command=self.clear_cache,
                                              font=self.fonts.get_font("medium",size=20))
        self.clear_cache_button.pack(fill="x",padx=5, pady=5)

        self.clear_auth_button = ctk.CTkButton(master=self.danger_zone_frame, text="Clear Auth",
                                                fg_color=self.colours.red,
                                                command=self.clear_auth,
                                                font=self.fonts.get_font("medium", size=20))
        self.clear_auth_button.pack(fill="x", padx=5, pady=5)

        self.revoke_provisioning_button = ctk.CTkButton(master=self.danger_zone_frame, text="Revoke Provisioning",
                                               fg_color=self.colours.red,
                                               command=self.revoke_provisioning,
                                               font=self.fonts.get_font("medium", size=20))
        self.revoke_provisioning_button.pack(fill="x", padx=5, pady=5)

    def open_admin_util(self):
        from Client.backend.admin_util import AdminUtil
        AdminUtil()

    def clear_cache(self):
        if messagebox.askokcancel("Clear Cache",
                               "WARNING: clearing your sync cache will remove all unsynced data.\nYou will loose any changes that have not been synced to the server."):
            for file in os.listdir("data/app_data/dynamic/sync_cache/assignments"):
                os.remove("data/app_data/dynamic/sync_cache/assignments/"+file)
            for file in os.listdir("data/app_data/dynamic/sync_cache/work"):
                os.remove("data/app_data/dynamic/sync_cache/work/"+file)
    def clear_auth(self):
        if messagebox.askokcancel("Clear Auth",
                                  "WARNING: clearing your auth will revoke your server authentication.\nYou will not be able to sync your work until you re-authenticate."):
            if os.path.exists("data/app_data/dynamic/connection/token"):
                os.remove("data/app_data/dynamic/connection/token")

    def revoke_provisioning(self):
        if messagebox.askokcancel("Revoke Provisioning",
                                  "WARNING: Revoking your provisioning will prevent you from EVER connecting to the server again.\nYou will not be able to connect to your school.\nYou will need ask your administrator to reprovision your client."):
            if simpledialog.askstring("Are you sure?","Please Type \"REVOKE PROVISIONING\" to confirm" )=="REVOKE PROVISIONING":
                print("REVOKE PROVISIONING")
                os.remove("data/app_data/dynamic/connection/token")
                os.remove("data/app_data/dynamic/connection/provision.json")
                os.remove("data/app_data/dynamic/connection/server.pem")



