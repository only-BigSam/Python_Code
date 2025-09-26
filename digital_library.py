import os
import re
def main():
    print()
    print(".....Welcome To Our Library.....")
    print()
    print("1. Add Book")
    print("2. Mark Book As Read")
    print("3. Search Book")

    try:
        opt = int(input("Enter Choice Here: "))
        if opt > 3:
            try:
                print()
                print("Enter One Of The Given Options")
                print()
            finally:
                redo()

    except ValueError:
        print()
        print("Enter One Of The Given Options")
        print()
        redo()

    if opt > 3:
        try:
            pass
        except:
            print("Enter One Of The Given Options")
            redo()
    if opt == 1:
        add()
    elif opt == 2:
        read()
    elif opt == 3:
        search()


def redo():
    print("1. Add Book")
    print("2. Mark Book As Read")
    print("3. Search Book")

    try:
        print()
        opt = int(input("Enter Choice Here: "))
        if opt > 3:
            try:
                print()
                print("Enter One Of The Given Options")
                print()
            finally:
                redo()

    except ValueError:
        print()
        print("Enter One Of The Given Options")
        print()
        redo()
    if opt == 1:
        add()
    elif opt == 2:
        read()
    elif opt == 3:
        search()



file1 = open("Titles.txt", "x")
with open("Titles.txt", "w") as k:
    file1.write("The Python Cookbook \n")
    file1.write("1984 \n")
    file1.write("To Kill a Mockingbird \n")
    file1.write("The Pragmatic Programmer \n")
    file1.write("Dune \n")

file2 = open("Authors.txt", "x")
with open("Authors.txt", "w") as l:
    file2.write("David Beazley \n")
    file2.write("George Orwel \n")
    file2.write("Harper Lee \n")
    file2.write("Andy Hunt \n")
    file2.write("Frank Herbert \n")

file3 = open("Years.txt", "x")
with open("Years.txt", "w") as m:
    file3.write("2013 \n")
    file3.write("1849 \n")
    file3.write("1960 \n")
    file3.write("1999 \n")
    file3.write("1965 \n")

file4 = open("Genre.txt", "x")
with open("Genre.txt", "w") as m:
    file4.write("Programming \n")
    file4.write("Fiction \n")
    file4.write("Fiction \n")
    file4.write("Programming \n")
    file4.write("Science Fiction \n")

def add():
    title = input("Enter The Name Of The Title You Would Like To Add: ")
    with open("Titles.txt", "a") as t:
        t.write("f'{title}\n")
    author = input("Enter The Author's Name: ")
    with open("Authors.txt", "a") as a:
        a.write("f'{author}\n")
    year = input("Enter Which Year The Book Was Published: ")
    with open("Years.txt", "a") as y:
        y.write("f'{year}\n")
    genre = input("Enter The Genre Of The Book: ")
    with open("Genre.txt", "a") as g:
        g.write("f'{genre}\n")

    print("Your Book Has Been Added")

    back = input("....Back To Main Menu: Y/N....")
    if back == "Y" or "y":
        main()
    elif back == "N" or "n":
        exit()
    return title
    

def read():
    with open("Titles.txt") as z:
        data = z.read
        print(data)
        opt = input("Select Which Book To Add As Read: ")
        red = open("read.txt", "x")
        if opt == 1:
            with open("read.txt", "a") as f:
                f.write("The Python Cookbook\n")
        elif opt == 2:
            with open("read.txt", "a") as g:
                g.write("1984\n")
        elif opt == 3:
            with open("read.txt", "a") as h:
                h.write("To Kill A Mocking Bird\n")
        elif opt == 4:
            with open("read.txt", "a") as i:
                i.write("The Pragmatic Programmer\n")
        elif opt == 5:
            with open("read.txt", "a") as j:
                j.write("Dune\n")
        elif opt == 6:
            with open("read.txt", "a") as f:
                f.write("f'{title}'\n")
        print()
        print("Book Has Been Marked As Read")

    back = input("....Back To Main Menu: Y/N....")
    if back == "Y" or "y":
        main()
    elif back == "N" or "n":
        exit()

def search():
    with open("Titles.txt", "r") as t:
        with open("Authors.txt", "r") as a:
            with open("Genre.txt", "r") as g:
                inp = input("Enter The TiTle,Author or Genre")
                find = re.findall(inp, (t, a, g))
                print(find.group())
    back = input("....Back To Main Menu: Y/N....")
    if back == "Y" or "y":
        main()
    elif back == "N" or "n":
        exit()


main()