books = {}


def SeperateEntries(bookIndex, startEntry):
    wantedEntry = ""
    
    with open("Library-Database.txt", "r") as f:
        startChar=0
        wantedEntry=''
        for i, line in enumerate(f):
            if i == bookIndex:             
                for char in line:
                    if startChar == startEntry:
                        if char != ",":
                            wantedEntry = wantedEntry + char
                        else:
                            return(wantedEntry)
                    elif char == ",":
                        startChar += 1

def initialize():
    with open("Library-Database.txt", "r") as f:
        for i, line in enumerate(f):
            name = SeperateEntries(i, 0)
            author = SeperateEntries(i, 1)
            isbn = SeperateEntries(i, 2)
            genre = SeperateEntries(i,3)
            available = SeperateEntries(i, 4)
            timesBorrowed = int(SeperateEntries(i,5))
            
            books[name] = {"Name":name,"Author":author,"iSBN":isbn,"Genre":genre,"Available":available,"Borrowed":timesBorrowed}     
        return books

def Search(searchBy, searchTerm, searchOrValue):
    for i in books:
        match searchBy:
            case "Author":
                if books[i].get("Author") == searchTerm:
                    print(books[i])
            case "Name":
                if books[i].get("Name") == searchTerm:
                    print(books[i])
            case "iSBN":
                if books[i].get("iSBN") == searchTerm:
                    if(searchOrValue):
                        print(books[i])
                    else:
                        return(i)
            case "Genre":
                if books[i].get("Genre") == searchTerm:
                    print(books[i])
            case "Available":
                if books[i].get("Available") == searchTerm:
                    print(books[i])
            case "Times":
                if str(books[i].get("Times Borrowed")) == str(searchTerm):
                    print(books[i])
            case _:
                print("Incorrect Formatting")

def Add(name, author, isbn, genre, available,borrowed):
    books[name] = {"Name":name,"Author":author,"iSBN":isbn,"Genre":genre,"Available":available,"Borrowed":borrowed}

def Modify(name, thingModifying, modifyTo, dataCollection):
    if name in books:
        if(dataCollection):
            x = int(books[name].get("Borrowed"))
            print(books[name].get("Borrowed"))
            y = x + 1
            z = books[name]
            z["Borrowed"] = y
            books[name] = z
        else:
            x = books[name]
            x[thingModifying] = modifyTo
            books[name] = x
    else:
        print("Apologies we don't have that book")

    
def DeInit():
    with open("Library-Database.txt", "w") as f:
        for i, book in enumerate(books):
         f.write(books[book].get("Name") + ','+books[book].get("Author") + ','+books[book].get("iSBN") + ','+books[book].get("Genre") + ','+books[book].get("Available") + ',' +str(books[book].get("Borrowed")) + "," + "\n")
    
def Borrow(name, outOrIn):
    if(outOrIn):
        Modify(name, "Available", "Unavailable", False)
        Modify(name, "Borrowed", 1,True)