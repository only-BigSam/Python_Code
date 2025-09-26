#tkinter is used in opening windows.  It's a built in library
#more are PyQt, Kivy(It's used to build both desktop and mobile apps for any software)
# it uses buttons,text buttons,windows

#Research difference btw libraries,framework, packages and modules

#Widget placement.....grid, pact(vertical and horizontal), absolute(x, y)
from tkinter import *

def greet():
    username = text.get()
    message.configure(text = f'Welcome {username}')
    text.delete(0, END)

root = Tk()
root.title("GUI")
root.geometry("1500x850")   #size of window....Width by height


message = Label(text = "Enter Your name", font=("impact",20,"bold"), fg="black", bg="white")  #printing in guis, also background overwrites bg and fg gives the text colour 
#message.grid(row=0, column=0)  #takes in row=, column= )
message.pack()


text = Entry()  #used instead of input()
#text.grid(row=0,column=1)
text.pack()

submit = Button(text = "Submit", command = greet)
submit.pack()

#fg...foreground, bg...background
#.......................To create radio button use StringVar()............................

gender = StringVar()
male = Radiobutton(text = "male", variable = gender, value = "male")
female = Radiobutton(text = "female", variable = gender, value = "female")
male.pack()
female.pack()

root.mainloop()
