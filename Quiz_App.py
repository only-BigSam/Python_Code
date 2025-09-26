from tkinter import *
import random
correct_answers = []
user_answers = []


def total():
    score = len(list(set(correct_answers) & set(user_answers)))

def refresh():
    question.configure(text = f'{random.randint(1,10)} + {random.randint(1,10)}', font=("impact",20,"bold"), fg="black")
    question.pack

root = Tk()
root.title("QUIZ")
root.geometry("1500x8500")

for code in range(3):
    number1 = random.randint(1,10)
    number2 = random.randint(1,10)

    message = Label(text = "Question Display", font=("impact",20,"bold"), fg="black")
    message.pack()

    question = Label(text = f'{number1} + {number2}', font=("impact",20,"bold"), fg="black")
    question.pack()

    correct_answer = number1 + number2
    correct_answers.append(correct_answer)

    answer = IntVar()
    answer1 = Radiobutton(text = f'{correct_answer}', variable = answer, value = "answer1")
    answer1.pack()
    answer2 = Radiobutton(text = random.randint(1,20), variable = answer, value = "answer2")
    answer2.pack()
    answer3 = Radiobutton(text = random.randint(1,20), variable = answer, value = "answer3")
    answer3.pack()
    answer4 = Radiobutton(text = random.randint(1,20), variable = answer, value = "answer3")
    answer4.pack()

submit = Button(text = "Submit", command = refresh)
submit.pack()

root.mainloop()