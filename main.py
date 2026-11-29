import tkinter as tk

root = tk.Tk() #Creates the main application window

form = tk.Frame(root)
form.grid()
tk.Label(form, text="Novels: ").grid(column=0,row=0)
tk.Button(form, text="Go").grid(column=1,row=0)

tk.Label(form, text="Short Stories: ").grid(column=0,row=1)
tk.Button(form, text="Go").grid(column=1,row=1)

tk.Label(form, text="Agents: ").grid(column=0,row=2)
tk.Button(form, text="Go").grid(column=1,row=2)

tk.Label(form, text="Magazines: ").grid(column=0,row=3)
tk.Button(form, text="Go").grid(column=1,row=3)

root.mainloop() #Starts the event loop, keeps the window responsive