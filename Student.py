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
    with open("Library-Database.txt", "r") as f:
        for i, line in enumerate(f):
            id = SeperateStudents(i, 0)
            name = SeperateStudents(i, 1)
            borrowed = SeperateStudents(i, 2)
            fines = SeperateStudents(i,3)
            students[id] = {}   