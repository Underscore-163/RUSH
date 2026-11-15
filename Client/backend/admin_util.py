import json
import os
import tkinter as tk
import tkinter.simpledialog
import tkinter.messagebox
import requests


class AdminUtil(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        if os.getcwd().split("\\")[-1] == "backend":
            os.chdir("..")

        with open("data/app_data/dynamic/connection/provision.json") as f:
            self.connection_config=json.load(f)

        self.rowconfigure(index=list(range(4)), uniform="_", weight=10, pad=10)
        self.columnconfigure(index=list(range(3)), uniform="-", weight=10, pad=10)

        self.title("Admin Utility")
        self.iconbitmap("data/app_data/static/assets/RUSH_icon-outline.ico")
        self.geometry("400x115")
        self.resizable(False,False)

        self.token_1_input=tk.Entry(self)
        self.token_1_input.grid(row=0,column=1,sticky="ew",columnspan=3,pady=5)
        self.token_2_input = tk.Entry(self)
        self.token_2_input.grid(row=1, column=1, sticky="ew", columnspan=3,pady=5)
        self.token_3_input = tk.Entry(self)
        self.token_3_input.grid(row=2, column=1, sticky="ew", columnspan=3,pady=5)

        for i in range(3):
            tk.Label(self,text=f"Token {i+1}").grid(column=0,row=i)

        self.add_user_button=tk.Button(self,
                                       text="Add User",
                                       command=self.add_user)
        self.add_group_button = tk.Button(self,
                                         text="Add Group",
                                         command=self.add_group)
        self.add_user_to_group_button = tk.Button(self,
                                         text="Add User To Group",
                                         command=self.add_user)

        self.add_user_button.grid(row=3,column=0,sticky="nsew")
        self.add_group_button.grid(row=3,column=1,sticky="nsew")
        self.add_user_to_group_button.grid(row=3,column=2,sticky="nsew")

        self.mainloop()

    def add_user(self):
        headers={
            "token_1": self.token_1_input.get(),
            "token_2": self.token_2_input.get(),
            "token_3": self.token_3_input.get(),
        }
        params={
            "username": tkinter.simpledialog.askstring("Username","Username",parent=self),
            "password": tkinter.simpledialog.askstring("Password","Password",parent=self),
            "friendly_name": tkinter.simpledialog.askstring("Friendly Name","Friendly Name",parent=self)
        }
        response=requests.post(f"https://{self.connection_config["address"]}/admin/add_user",
                      headers=headers,
                      params=params,
                      verify=f"data/app_data/dynamic/connection/{self.connection_config["certificate"]}"
                      )
        tkinter.messagebox.showinfo("Response",f"Status Code: {response.status_code}\nUserID: {response.content}")

    def add_group(self):
        headers = {
            "token_1": self.token_1_input.get(),
            "token_2": self.token_2_input.get(),
            "token_3": self.token_3_input.get(),
        }
        params = {
            "group_name": tkinter.simpledialog.askstring("Group Name", "Group Name", parent=self),
            "group_admin": tkinter.simpledialog.askstring("Group Admin", "Group Admin", parent=self),
        }
        response = requests.post(f"https://{self.connection_config["address"]}/admin/add_group",
                                 headers=headers,
                                 params=params,
                                 verify=f"data/app_data/dynamic/connection/{self.connection_config["certificate"]}"
                                 )
        tkinter.messagebox.showinfo("Response", f"Status Code: {response.status_code}\nGroupID: {response.content}")

    def add_user_to_group(self):
        headers = {
            "token_1": self.token_1_input.get(),
            "token_2": self.token_2_input.get(),
            "token_3": self.token_3_input.get(),
        }
        params = {
            "user_id": tkinter.simpledialog.askstring("User ID", "User ID", parent=self),
            "group_id": tkinter.simpledialog.askstring("Group ID", "Group ID", parent=self),
        }
        response = requests.post(f"https://{self.connection_config["address"]}/admin/add_user_to_group",
                                 headers=headers,
                                 params=params,
                                 verify=f"data/app_data/dynamic/connection/{self.connection_config["certificate"]}"
                                 )
        tkinter.messagebox.showinfo("Response", f"Status Code: {response.status_code}")
