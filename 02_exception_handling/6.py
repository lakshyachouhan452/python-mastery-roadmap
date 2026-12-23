'''Task 6 — Fault-tolerant program Hard

Create a program that reads numbers from a 
file and calculates their average. Handle missing files,
invalid values and empty files without crashing.'''


def calculates_avg(path=""):
    try:
        with open(path,"r")as f:
            
            total,count=0,0
            for line in f:
                line=line.strip()
                if not line:continue
                try:
                    line=float(line)
                    count+=1
                    total+=line
                except ValueError:
                    print("invalid information given.")
                    return
            try :
                print("avg is :",total/count )
            except ZeroDivisionError:
                print("file is empty or no valid numbers.")
    except FileNotFoundError:
        print("File Not Found .")
calculates_avg("try.txt")