from tkinter import *

# def feedback():
#     feed = fb.get()
#     with open("feedback.txt", "w") as file:
#         file.write(f'{feed}')

def username():
    na = name.get()
    message.configure(text = f'Thanks For Your Feedback {na}')
    sent = opt.get
    with open("feedback.txt", "w") as file:
        file.write(f'{sent}')
    name.delete(0, END)
    password.delete(0, END)

def sentiment():
    message.configure(text = f'Thanks For Your Feedback')
    sent = opt.get
    with open("sentiment.txt", "w") as file:
        file.write(f'{sent}')
    username()
    


root = Tk()
root.title("FEEDBACK COLLECTOR")
root.geometry("1500x850")

message = Label(text = "Enter Your Name And FeedBack", font=("impact",20,"bold"), fg="black")
message.pack()

name = Entry()
name.pack()

password = Entry()
password.pack()

# fb = Entry()
# fb.pack

opt = StringVar()
bad = Radiobutton(text = "BAD", variable = opt, value = "bad")
bad.pack()
average = Radiobutton(text = "AVERAGE", variable = opt, value = "average")
average.pack()
good = Radiobutton(text = "GOOD", variable = opt, value = "good")
good.pack()
excellent = Radiobutton(text = "EXCELLENT", variable = opt, value = "excellent")
excellent.pack()

submit = Button(text = "SUBMIT", command = sentiment)
submit.pack()

root.mainloop()