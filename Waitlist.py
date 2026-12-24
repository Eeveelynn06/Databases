import queue as q
waitlist = {}

def Seperate(studentIndex, startEntry):
    wantedEntry = ""
    
    with open("Waitlist.txt", "r") as f:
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
                    return wantedEntry.rstrip("\r\n")

def WaitlistCheck(request, count):
    with open("Waitlist.txt", "r") as f:
            for i, line in enumerate(f):
                book = Seperate(i,0)
                if book == request:
                    output = q.Queue()
                    counting = 0 
                    for j in range(1, line.count(",")):      
                        output.put(Seperate(i,j))
                        counting +=1
                    if count:
                        return counting
                    else:
                        return output

def WaitlistAdd(book, id):
    # Read all lines first; writing to a file while iterating over it corrupts the stream
    with open("Waitlist.txt", "r") as f:
        lines = f.readlines()

    found = False
    new_lines = []
    for line in lines:
        if not line.strip():
            continue
        clean_line = line.rstrip("\r\n")
        name = clean_line.split(",", 1)[0]
        if name == book:
            # Ensure a trailing comma before appending the new student id
            if not clean_line.endswith(","):
                clean_line += ","
            new_lines.append(f"{clean_line}{id},\n")
            found = True
        else:
            # Keep other books' waitlists unchanged
            new_lines.append(f"{clean_line}\n")

    if not found:
        new_lines.append(f"{book},{id},\n")

    with open("Waitlist.txt", "w") as f:
        f.writelines(new_lines)