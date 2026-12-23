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