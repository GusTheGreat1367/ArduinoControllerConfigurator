"""
  ____   __  __    _    ____  
 / ___| |  \/  |  / \  |  _ \ 
| |     | |\/| | / _ \ | |_) |
| |___  | |  | |/ ___ \|  __/ 
 \____| |_|  |_/_/   \_\_|    
 
 The tool to map joystick inputs to an arduino
 """

import tkinter as tk
from tkinter import ttk
import string

options = list(string.ascii_lowercase)
root = tk.Tk()
root.title("Controller mapping")
root.geometry("500x500")
root.resizable(False, False)
root.configure(bg="#2b2b2b")


def verify():
    if cb.get() in options and cb1.get() in options and cb2.get() in options and cb3.get() in options and cb4.get() in options: 
      t="c"+cb.get() + cb1.get() + cb2.get() + cb3.get() + cb4.get()
    else:
       t="ERROR"
    l.config(text=t)

label = tk.Label(root, text="Controller configuration", bg="#2b2b2b", fg="white", font=("Consolas", 24, "bold"))
labell = tk.Label(root, text="Fill this out to map the controller inputs", bg="#2b2b2b", fg="white", font=("Consolas", 10, "bold"))
label.pack(pady=10)
labell.pack(pady=10)
la = tk.Label(root, text="Controller up", bg="#2b2b2b", fg="white", font=("Consolas", 10, "bold")).pack()
cb = ttk.Combobox(root, values=options, state="readonly")
cb.set("Controller up")
cb.pack(pady=10)
la = tk.Label(root, text="Controller down", bg="#2b2b2b", fg="white", font=("Consolas", 10, "bold")).pack()
cb1 = ttk.Combobox(root, values=options, state="readonly")
cb1.set("Controller down")
cb1.pack(pady=10)
la = tk.Label(root, text="Controller left", bg="#2b2b2b", fg="white", font=("Consolas", 10, "bold")).pack()
cb2 = ttk.Combobox(root, values=options, state="readonly")
cb2.set("Controller left")
cb2.pack(pady=10)
la = tk.Label(root, text="Controller right", bg="#2b2b2b", fg="white", font=("Consolas", 10, "bold")).pack()
cb3 = ttk.Combobox(root, values=options, state="readonly")
cb3.set("Controller right")
cb3.pack(pady=10)
la = tk.Label(root, text="Controller click", bg="#2b2b2b", fg="white", font=("Consolas", 10, "bold")).pack()
cb4 = ttk.Combobox(root, values=options, state="readonly")
cb4.set("Controller click")
cb4.pack(pady=10)
b = tk.Button(root, text="Finalize", command=verify).pack(pady=10)
l = tk.Label(root, text="", font=("Consolas", 10, "bold"))
l.pack(pady=10)
root.mainloop()
