from tkinter import *
 

def celsius():
    val = value.get()
    val1 = int(val)
    cel = (val1 - 32) * (5 / 9)
    message2.configure(text = f'The Tempereture Is {cel} Degrees Celsius')

def fahrenheit():
    val = value.get()
    val1 = int(val)
    fahr = val1 * ((9 / 5) + 32)
    message2.configure(text = f'The Tempereture Is {fahr} Degrees Fahrenheit')

def conv():
    opt = temp.get()
    if opt == "celsiusr":
        celsius()
    else:
        fahrenheit()
    value.delete(0, END)
        

root = Tk()
root.title("Temperature Converter")
root.geometry("1500x850")


message = Label(text = "Temperature converter", font =("Safiro", 30, "bold"), fg = "black")
message.pack()

message2 = Label(text = "Choose Your Temperature To Be Converted", font =("Safiro", 21), fg = "black")
message2.pack()

value = Entry()
value.pack()

temp = StringVar()
celsiusr = Radiobutton(text = "Fahrenheit  To Celsius", variable = temp, value = "celsiusr")
fahrenheitr = Radiobutton(text = "Celsius To Fahrenheit", variable = temp, value = "fahrenheitr")
celsiusr.pack()
fahrenheitr.pack()

submit = Button(text = "Enter", command = conv)
submit.pack()

root.mainloop()