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
                if startChar == startEntry:
                    return wantedEntry.rstrip("\r\n")

def initialize():
    with open("Library-Database.txt", "r") as f:
        for i, line in enumerate(f):
            if not line.strip():
                continue
            name = SeperateEntries(i, 0)
            author = SeperateEntries(i, 1)
            isbn = SeperateEntries(i, 2)
            genre = SeperateEntries(i,3)
            available = SeperateEntries(i, 4)
            timesBorrowed = int(SeperateEntries(i,5) or 0)
            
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
            case "Times" | "Borrowed":
                if str(books[i].get("Borrowed")) == str(searchTerm):
                    print(books[i])
            case _:
                print("Incorrect Formatting")

def Add(name, author, isbn, genre, available,borrowed):
    books[name] = {"Name":name,"Author":author,"iSBN":isbn,"Genre":genre,"Available":available,"Borrowed":int(borrowed)}

def Modify(name, thingModifying, modifyTo, dataCollection):
    if name in books:
        if(dataCollection):
            x = int(books[name].get("Borrowed") or 0)
            print(books[name].get("Borrowed"))
            y = x + 1
            z = books[name]
            z["Borrowed"] = y
            books[name] = z
        else:
            x = books[name]
            x[thingModifying] = modifyTo
            books[name] = x
            if thingModifying == "Name" and modifyTo !=name:
                books[modifyTo] = books.pop(name)
    else:
        print("Apologies we don't have that book")

    
def DeInit():
    with open("Library-Database.txt", "w") as f:
        for i, book in enumerate(books):
         f.write(str(books[book].get("Name") or "") + ','+str(books[book].get("Author") or "") + ','+str(books[book].get("iSBN") or "") + ','+str(books[book].get("Genre") or "") + ','+str(books[book].get("Available") or "") + ',' +str(books[book].get("Borrowed") if books[book].get("Borrowed") is not None else 0) + "," + "\n")
    
def Borrow(name, outOrIn):
    x = books[name]
    # Compare against the string "Available" since any non-empty string is truthy.
    if outOrIn and x["Available"] == "Available":
        Modify(name, "Available", "Unavailable", False)
        Modify(name, "Borrowed", 1, True)
    # Return the book when outOrIn is False.
    elif not outOrIn:
            Modify(name, "Available", "Available", False)