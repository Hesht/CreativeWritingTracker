import sys
sys.path.insert(0, "./Views")
sys.path.insert(0, "./Controllers")
sys.path.insert(0, "./Models")

import tkinter as tk
from views import MainMenu 
from views import Novels 
from mainController import MainMenuController 
from novelController import NovelController 

class creativeTrackerApp(tk.Tk):
    
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        
        container.grid_rowconfigure(0, weight = 1)
        container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        
        for F in (MainMenuController, NovelController):
            frame = F.getView(F, container, self)
            self.frames[type(frame)] = frame
            
            frame.grid(row = 0, column = 0, sticky = "nsew")
        
        self.show_frame(MainMenu)

    def show_frame(self, cont):
        print(f"Printing frame: {cont}")
        frame = self.frames[cont]
        frame.tkraise()
        print(f"Frame {cont} has printed")


app = creativeTrackerApp()
app.mainloop()