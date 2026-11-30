import tkinter as tk
from tkinter import ttk

class MainMenu(tk.Frame):
    def __init__(self, parent, sceneController):
        tk.Frame.__init__(self, parent)
        
        label = ttk.Label(self, text="Main Menu")
        
        label.grid(row=4, column=2, padx = 10, pady = 10)
        
        ttk.Label(self, text="Novels: ").grid(column=0,row=0, padx = 10, pady = 10)
        ttk.Button(self, text="Go", command = lambda : sceneController.show_frame(Novels)).grid(column=1,row=0, padx = 10, pady = 10)

        ttk.Label(self, text="Short Stories: ").grid(column=0,row=1, padx = 10, pady = 10)
        ttk.Button(self, text="Go").grid(column=1,row=1, padx = 10, pady = 10)

        ttk.Label(self, text="Agents: ").grid(column=0,row=2, padx = 10, pady = 10)
        ttk.Button(self, text="Go").grid(column=1,row=2, padx = 10, pady = 10)

        ttk.Label(self, text="Magazines: ").grid(column=0,row=3, padx = 10, pady = 10)
        ttk.Button(self, text="Go").grid(column=1,row=3, padx = 10, pady = 10)
    
class Novels(tk.Frame):
    def __init__(self, parent, sceneController, novels):
        tk.Frame.__init__(self, parent)
        
        label = ttk.Label(self, text="Novels")
        i = 0
        
        for novel in novels:
            ttk.Label(self, text=f"Novel: {novel.title}").grid(column=0,row=i, padx = 10, pady = 10)
            ttk.Button(self, text="Go", command = lambda : sceneController.show_frame(MainMenu)).grid(column=1,row=i, padx = 10, pady = 10)
            i = i+1
        
        ttk.Label(self, text="Return to Main Menu: ").grid(column=0,row=0, padx = 10, pady = 10)
        ttk.Button(self, text="Go", command = lambda : sceneController.show_frame(MainMenu)).grid(column=1,row=0, padx = 10, pady = 10)
    