from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry('200x200')

def virus_alert():
    messagebox.askquestion("Virus Alert!", "Your computer has deteced a Virus!")

button = Button(root, text="Click Me!", command=virus_alert)
button.place(x = 40, y = 80)

root.mainloop()