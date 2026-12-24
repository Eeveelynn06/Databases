lName = "Library-Database"

def File(database):
    match database:
        case 1:
            return "Library-Database.txt"
        case 2:
            return "Loaner-Database.txt"
        case _:
            raise ValueError(f"Unknown databse id: {database}")

#Add a new book
def append(string, file):
    lName = File(file)
    with open(lName, "a") as a:
        a.write("\n" + string)

#Correct a book input (availability typically)
def overwrite(string, line, file):
    lName = File(file)
    with open(lName, "r") as r:
        lines_list = r.readlines()
    if 0 <= lines < len(lines_list):
        liens_list[line] = string + ("\n" if not string.endswith("\n") else "")
    with open(lName, "w") as w:
        w.writelines(lines_list)

#Read entire database
def read(file):
    lName = File(file)
    with open(lName, "r") as r:
        lines_list = r.readlines()
    x = 0
    while x <= len(lines_list) - 1:
        print(lines_list[x])
        x += 1

#read a specific line
def readLine(line, file):
    lName = File(file)
    with open(lName, "r") as r:
            lines_list = r.readlines()
    print(lines_list[line])


#Find a book without knowing where it is
#Find using a term
def find(searchTerm, file):
    lName = File(file)
    with open(lName,"r") as f:
        lines_list = f.readlines()
    x = 0
    while x != len(lines_list):
        if searchTerm in lines_list[x]:
            print(lines_list[x])
        x += 1

#Add a book in the middle of the database
#For the case of adding to Genre
def add(Name, Author, ISBN, Genre, Available, file):
    lName = File(file)
    with open(lName, "r") as aIG:
        lines_list = aIG.readlines()
    x = 0
    genreLine = 0
    authorLine = 0
    nameLine = 0
    while x < len(lines_list):
        if Genre in lines_list[x]:
            genreLine = x
            break
        x += 1
    while genreLine < len(lines_list):
        if Author in lines_list[genreLine]:
            authorLine = genreLine
            break
        else:
            genreLine += 1
    while authorLine < len(lines_list):
        if Name in lines_list[authorLine]:
            nameLine = authorLine
            break
        authorLine += 1
    if nameLine != 0:
        budge(nameLine, file)
        overwrite(Name + " , " +  Author + " , " + ISBN + " , " + Genre + " , " + Available, nameLine, file)
    else:
        append(Name + " , " +  Author + " , " + ISBN + " , " + Genre + " , " + Available, file)

#Move list down one index, starting from point
def budge(fromIndex, file):
    lName = File(file)
    with open(lName, "r") as f:
        lines_list = f.readlines()
    lines_list.insert(fromIndex, "0\n")
    with open(lName, "w") as f:
        f.writelines(lines_list)

#Add a new student to a books waitlist
def Waitlist(bookIndex, newStudentIndex):
    with open("Library-Database.txt", "r+") as f:
        book = f.readlines()
        if 0 <= bookIndex < len(book):
            return book[bookIndex]


def FindStudentID(studentIndex):
    studentID = ""
    with open("Student-Database.txt", "r") as f:
        lines = f.readlines()
    if 0 <= studentIndex < len(lines):
        for char in lines[studentIndex]:
            if char == ",":
                break
            else:
                studentID = studentID + char
    return studentID