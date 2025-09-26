from tkinter import *

weight_list = []
height_list = []
def BMI():
    a = int(weight.get())
    b = int(height.get())
    BMIc = a / b
    message.configure(text = f'Your BMI Is {BMIc}')

def weigh():
    value1 = weight.get()
    weight.delete(0, END)
    submit.configure(text = "ENTER", command = BMI)
    return value1


root = Tk()
root.title("BMI CALCULATOR")
root.geometry("1500x850")

Title = Label(text = "BMI CALCULATOR",  font = ("Safiro", 30, "bold"), fg = "black")
Title.pack()

message = Label(text = "Enter Your Weight And Height", font =("Safiro", 21), fg = "black")
message.pack()

gender = StringVar()
male = Radiobutton(text = "Male", variable = "gender", value = "male")
male.pack()
female = Radiobutton(text = "Female", variable = "gender", value = "female")
female.pack()

weight = Entry()
weight.pack()

height = Entry()
height.pack()

submit = Button(text = "ENTER", command = weigh)
submit.pack()

root.mainloop()