from tkinter import *

root=Tk()
root.title("main")
root.geometry("400x300")

def topwin():
    top=Toplevel()
    top.geometry("180x300")
    top.title("toplevel")
    l2=Label(top,text="this is toplevel window")
    l2.pack()
    top.mainloop()
l=Label(root,text="this is root window")
btn=Button(root,text="click to open new window", command=topwin)

l.pack()
btn.pack()
root.mainloop()
