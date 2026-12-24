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
            valueToModify = int(input("Modify? : (1)Title " \
                        "(2)Genre " \
                        "(3)Author " \
                        "(4)ISBN " \
                        "(5)Availability " \
                        "(6)Times Borrowed "))
            modifyTo = input("Please enter what you are modifying it to: ")
            # Look up the book's dictionary key (title) from its ISBN before modifying
            targetName = book.Search("iSBN", toModify, False)
            if targetName is None:
                print("Apologies we don't have that book")
            else:
                # Call book.Modify (not book.Search) with dataCollection=False to overwrite the chosen field
                match valueToModify:
                    case 1:
                        book.Modify(targetName, "Name", modifyTo, False)
                    case 2:
                        book.Modify(targetName, "Genre", modifyTo, False)
                    case 3:
                        book.Modify(targetName, "Author", modifyTo, False)
                    case 4:
                        book.Modify(targetName, "iSBN", modifyTo, False)
                    case 5:
                        book.Modify(targetName, "Available", modifyTo, False)
                    case 6:
                        book.Modify(targetName, "Borrowed", int(modifyTo), False)
        case 6:
            title = input("Please entire the books title, be exact")
            output = wl.WaitlistCheck(title, False)
            # Guard against missing waitlist entries (WaitlistCheck returns None) or empty queues
            if output is None:
                print("No waitlist for this book")
            else:
                count = wl.WaitlistCheck(title, True)
                if count > 0:
                    output2 = output.get() + " , "
                    for i in range(count - 1):
                        output2 = output2  + output.get() + " , "
                    print(output2)
                else:
                    print("Waitlist is empty")
            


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
            if x.upper() == "Y":
                y = int(input("What is your student it? "))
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
            id = input("Please provide student id: ")
            index = list(students)
            if id in index:
                print(students[id])
            else:
                print("id cannot be found")
        case 2:
            Borrow()
        case 3:
            book = input("Which book? ")
            output = wl.WaitlistCheck(book, False)
            if output is None:
                print("No waitlist for this book")
            else:
                items = []
                while not output.empty():
                    items.append(output,get())
                print(" , ".join(items))
        case 4:
            Graph()
        case 5:
            id = input("ID: ")
            name = input("Name: ")
            currentlyBorrowed = input("What book do they currently borrow: ")
            fine = int(input("Any fines: "))
            student.Add(id, name, currentlyBorrowed, fine)
            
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