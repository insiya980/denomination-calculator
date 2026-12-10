from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk

root=Tk()
root.geometry("650x400")
root.configure(bg="light blue")
root.title("Denomination counter")

upload=Image.open("img.png")
upload=upload.resize((300,300))
image=ImageTk.PhotoImage(upload)

label=Label(root,image=image,bg="light blue")
label.place(x=180,y=20)

label1=Label(
    root,
    text="Hey User! , Welcome to Denomination Counter",
    bg="light blue"
)
label1.place(relx=0.5,y=340,anchor=CENTER)

def msg():
    msgbox=messagebox.showinfo("Alert", "Do youn want to calculate the denomination count?" )

    if msgbox=="ok":
        topwin()

button1=Button(
    root,
    text="Click here to get started!",
    command=msg,
    bg="brown"
    fg="white"
)

button1.place(x=260,y=360)

def topwin():
    top=Toplevel()
    top.