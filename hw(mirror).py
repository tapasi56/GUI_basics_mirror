from tkinter import *

root = Tk()
root.geometry("100x100")

root.title("Mirror app")

copy_text = Entry.get()

box = Entry(root, width= 30).place(x=40, y=80)
copy= Button(root, text= "Copy Text", command=copy_text)