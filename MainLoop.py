import Book as book
import Waitlist as wl
import Student as student
import queue as q

def Library():
    library1 = int(input("LIBRARY PLEASE INPUT NUMBER:" \
    "(1)Find Book" \
    "(2)Borrow Book" \
    "(3)Access Most Borrowed" \
    "(4)Add Book" \
    "(5)Fix Book Entry"
    "(6)Read Book Waitlist"))
    match library1:
        case 1:
            find = int(input("Search by:  " \
            "(1)Title " \
            "(2)Genre " \
            "(3)Author " \
            "(4)ISBN " \
            "(5)Availability " \
            "(6)Times Borrowed "))
            find2 = input("Provide the term to search: ")
            match find:
                case 1:
                    book.Search("Name", find2, True)
                case 2:
                    book.Search("Genre", find2, True)
                case 3:
                    book.Search("Author", find2, True)
                case 4:
                    book.Search("iSBN", find2, True)
                case 5:
                    book.Search("Available", find2, True)
                case 6:
                    book.Search("Borrowed", find2, True)
        case 2:
            Borrow()
        case 3:
            Graph()
        case 4:
            book.Add(name=input("Name: "), author=input("Author: "), isbn=input("ISBN: "), genre=input("Genre: "), available="Available", borrowed="0")
        case 5:
            toModify = input("Enter the ISBN for the book you are modifying: ")
            valueToModify = input("Modify? : (1)Title " \
                        "(2)Genre " \
                        "(3)Author " \
                        "(4)ISBN " \
                        "(5)Availability " \
                        "(6)Times Borrowed ")
            modifyTo = input("Please enter what you are modifying it to: ")
            match valueToModify:
                case 1:
                    book.Modify("Name",toModify, modifyTo, True)
                case 2:
                    book.Search("Genre",toModify, modifyTo, True)
                case 3:
                    book.Search("Author",toModify, modifyTo, True)
                case 4:
                    book.Search("iSBN",toModify, modifyTo, True)
                case 5:
                    book.Search("Availability",toModify, modifyTo, True)
                case 6:
                    book.Search("Times",toModify, modifyTo, True)
        case 6:
            title = input("Please entire the books title, be exact")
            output = wl.WaitlistCheck(title, False)
            count = wl.WaitlistCheck(title, True) - 1
            output2 = output.get() + " , "
            for i in range(count):
                output2 = output2  + output.get() + " , "
            print(output2)
            


def Graph():
    y = list(books)
    sorted_books = dict(sorted(books.items(), key = lambda item: int(item[1].get("Borrowed") or 0),reverse=True))
    for name, details in sorted_books.items():
        print(f"{name}:{details.get("Borrowed")}")
    
def Borrow():
    name = input("Input the name: ")
    if name in books:
        temp = books[name]
        if temp.get("Available") == "Available":
            book.Borrow(temp.get("Name"), True)
            print("Book is now borrowed")
        else:
            x = input("Apologies, this book is unavailable. Would you like to be added to the waitlist? [Y/N] ")
            y = int(input("What is your student id? "))
            if x == "Y":
                wl.WaitlistAdd(temp["Name"],y)
    else:
        print("Apologies we don't have that book")        

def Student():
    Student1 = int(input("What would you like to do: " \
    "(1) Access student details" \
    "(2) Borrow book" \
    "(3) View waitlists" \
    "(4) View most borrowed books" \
    "(5) Add student"))
    match Student1:
        case 1:
            id = int(input("Please provide student id: "))
            index = list(students)
            if id in index:
                print(students[id])
            else:
                print("id cannot be found")
        case 2:
            Borrow()
        case 3:
            book = input("Which book? ")
            wl.WaitlistCheck(book, False)
        case 4:
            Graph()
        case 5:
            id = int(input("ID: "))
            name = input("Name: ")
            currentlyBorrowed = input("What book do they currently borrow: ")
            fine = int(input("Any fines: "))
            Student.Add(id, name, currentlyBorrowed, fine)
            
books = book.initialize()
students = student.initialize()
while True:
    
    Menu1 = int(input("MENU PLEASE INPUT NUMBER:    " \
    "(1)Access Library " \
    "(2)Access Most Borrowed " \
    "(3)Access Student Account   "
    "(4)Quit "))

    match Menu1:
        case 1:
            Library()
        case 2:
            Graph()
        case 3:
            Student()
        case 4:
            book.DeInit()
            student.DeInit()
            False
            break