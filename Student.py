import Waitlist
students = {}

def SeperateStudents(studentIndex, startEntry):
    wantedEntry = ""
    
    with open("Student-Database.txt", "r") as f:
        startChar=0
        wantedEntry=''
        for i, line in enumerate(f):
            if i == studentIndex:             
                for char in line:
                    if startChar == startEntry:
                        if char != ",":
                            wantedEntry = wantedEntry + char
                        else:
                            return(wantedEntry)
                    elif char == ",":
                        startChar += 1
                if startChar == startEntry:
                    return wantedEntry,rstrip("\r\n")

def initialize():
    with open("Student-Database.txt", "r") as f:
        for i, line in enumerate(f):
            if not line:
                id = SeperateStudents(i, 0)
                name = SeperateStudents(i, 1)
                borrowed = SeperateStudents(i, 2)
                fines = SeperateStudents(i,3)
                students[id] = {"id" : id, "Name":name,"Borrowed":borrowed, "Fines":fines}
        return students

def Add(id, name, borrowed, fines):
    students[id] = {"id" : id, "Name":name,"Borrowed":borrowed, "Fines":fines}

def Search(searchBy, searchTerm):
    for i in students:
        match searchBy:
            case "id":
                if students[i].get("id") == searchTerm:
                    print(students[i])
            case "Name":
                if students[i].get("Name") == searchTerm:
                    print(students[i])
            case "Fines":
                if students[i].get("Fines") == searchTerm:
                    print(students[i])
            case _:
                print("Incorrect Formatting")

def Modify(id, thingModifying, modifyTo, dataCollection):
    if id in students:
        students[id][thingModifying] = modifyTo
    else:
        print("Student id not found")

def DeInit():
    with open("Student-Database.txt", "w") as f:
        for i, student in enumerate(students):
            s = students[student]
            f.write(
                f"{s.get('id') or ''},"
                f"{s.get('Name') or ''},"
                f"{s.get('Borrowed') or ''},"
                f"{s.get('Fines') if s.get('Fines') is not None else 0},\n"
            )
