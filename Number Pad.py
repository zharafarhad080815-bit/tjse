#Create a visual number pad interface using Tkinter! Students will learn to use nested loops, grid layout management, frames, and labels to build a phone-style number pad with organized rows and columns.
from tkinter import *
Root = Tk()
Root.title("Number Pad")
Root.geometry("300x400")
num=[["1","2","3"],["4","5","6"],["7","8","9"],["*","0","#"]]
for i in range(4):
    Root.rowconfigure(i,weight=1)
    Root.columnconfigure(i,weight=1)
    for j in range(3):
        frame=Frame(Root,borderwidth=1,relief="sunken")
        frame.grid(row=i,column=j,sticky="nsew")
        label=Label(frame,text=num[i][j],font=("Arial",30))
        label.pack(expand=True,fill="both")
Root.mainloop()