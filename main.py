import sys
sys.path.insert(0, "./Views")

import tkinter as tk
import mainMenu

root = tk.Tk() #Creates the main application window

mainMenu.mainMenu(root)

root.mainloop() #Starts the event loop, keeps the window responsive