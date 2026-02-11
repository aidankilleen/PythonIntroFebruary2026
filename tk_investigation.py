# tk_investigation.py

import tkinter as tk
root = tk.Tk()

def on_click():
    print("clicked")

button = tk.Button(root, text="Press Me", command=on_click)
button.place(x=10, y=10)

root.mainloop()

