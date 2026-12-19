import tkinter as tk
root=tk.Tk()
root.geometry("350x350")
top = tk.Toplevel(root)
def cx():
    tk.Label(root, text="GRAZIEE!", font=20).pack()
def no():
     
    tk.Label(root, text="ora chiamo il bidello, preparati...", font=25).pack()
def onr():
    tk.Label(top, text='GRAZIE!!!', font=36).pack()
def bn():
    tk.Label(top, text="siamo delusi :-(", font=36).pack()
def sc():
    tk.Label(top, text="bella scelta, quindi non interroga, vero?", font=36).pack()
    tk.Button(top, text="va bene", command=onr).pack()
    tk.Button(top, text='interrogo comunque', command=bn).pack()
def so():
    top.geometry('410x410')
    top.lift()
    top.attributes('-topmost', True)
    top.focus_force()
    tk.Label(top, text="scelga chi interrogare:", font=22).pack()
    tk.Checkbutton(top, text="nessuno ;-)", font=16, command=sc).pack()
    tk.Checkbutton(top, text="se stesso", font=16, command=sc).pack()
    tk.Checkbutton(top, text="il muro   (sa più roba di noi)", font=16, command=sc).pack()
tk.Label(root, text="non interroghi perfavore", font=68).pack()
tk.Button(root, text="accetto", font=36, command=cx).pack()
tk.Button(root, text="rifiuto", font=36, command=no).pack()
tk.Button(root, text="opzione segreta. . .", font=14, command=so).place(x=125/3, y=280)
root.mainloop()
