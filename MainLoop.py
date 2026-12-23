import Book as book
import Waitlist as wl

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
                    book.Search("Times", find2, True)
        case 2:
            isbn = input("Input the ISBN: ")
            book.Borrow(isbn, True)
        case 3:
            Graph()
        case 4:
            book.Add(name=input("Name: "), author=input("Author: "), isbn=input("ISBN: "), genre=input("Genre: "), available="Available")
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
            count = wl.WaitlistCheck(title, True)
            output2 = ""
            for i in range(count):
                if i == 0:
                    output2 = output.get() + " , "
                output2 = output2 + " , " + output.get()
            print(output2)
            


def Graph():
    print("b")

def Student():
    Student1 = int(input("What would you like to do: " \
    "(1) Access student details" \
    "(2) Borrow book" \
    "(3) View waitlists" \
    "(4) View most borrowed books"))
    match Student1:
        case 1:
            print("case")
            
book.initialize()
while True:
    
    Menu1 = int(input("MENU PLEASE INPUT NUMBER:    " \
    "(1)Access Library " \
    "(2)Access Most Borrowed " \
    "(3)Access Student Account   "
    "(4)Quit "))

    match Menu1:
        case 1:
            Library()

        case 4:
            book.DeInit()
            False
            break