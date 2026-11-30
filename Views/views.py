import tkinter as tk
from tkinter import ttk

class mainMenu(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        
        label = ttk.Label(self, text="Main Menu")
        
        label.grid(row=4, column=2, padx = 10, pady = 10)
        
        label1 = ttk.Label(self, text="Novels: ")
        label1.grid(column=0,row=0, padx = 10, pady = 10)
        
        button1 = ttk.Button(self, text="Go")
        button1.grid(column=1,row=0, padx = 10, pady = 10)

        ttk.Label(self, text="Short Stories: ").grid(column=0,row=1, padx = 10, pady = 10)
        ttk.Button(self, text="Go").grid(column=1,row=1, padx = 10, pady = 10)

        ttk.Label(self, text="Agents: ").grid(column=0,row=2, padx = 10, pady = 10)
        ttk.Button(self, text="Go").grid(column=1,row=2, padx = 10, pady = 10)

        ttk.Label(self, text="Magazines: ").grid(column=0,row=3, padx = 10, pady = 10)
        ttk.Button(self, text="Go").grid(column=1,row=3, padx = 10, pady = 10)
    
class novels(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        
        label = ttk.Label(self, text="Novels")
    