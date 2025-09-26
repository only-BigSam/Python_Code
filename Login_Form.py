from tkinter import *

def login():
    if option == Yes:
        message.configure(text = "Successful Login")
    else:
        message.configure(text = "Successful Login")
    Username.delete(0, END)
    Password.delete(0, END)
        

root = Tk()
root.title("Login Form")
root.geometry("1500x850")

message = Label(text = "Enter Your Username And Password", font=("impact",20,"bold"), fg="black")
message.pack()

Username = Entry() 
Username.pack()

Password = Entry()
Password.pack()

message2 = Label(text = " ")
message2.pack()

option = StringVar()
Yes = Radiobutton(text = "Yes", variable = "option", value = "Yes")
Yes.pack()
No = Radiobutton(text = "No", variable = "option", value = "No")
No.pack()

submit = Button(text = "Submit", command = login)
submit.pack()

root.mainloop()