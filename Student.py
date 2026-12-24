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

def initialize():
    with open("Student-Database.txt", "r") as f:
        for i, line in enumerate(f):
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
    students = Search("id", id, False)
    students[id].update(thingModifying=modifyTo) 

def DeInit():
    with open("Student-Database.txt", "w") as f:
        for i, student in enumerate(students):
            f.write(students[student].get(("id")+students[student].get("Name")+students[student].get("Fines")))
