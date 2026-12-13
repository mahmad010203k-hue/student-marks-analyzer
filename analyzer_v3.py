students = {}
import os
if os.path.exists("students.txt"):
        with open("students.txt", "r") as file:
            for line in file:
                name,marks = line.strip().split(",")
                students[name]= int(marks)
while True:
    print("\n1. Add student")
    print("2. Show all")
    print("3. Show topper")
    print("4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        name=input("Enter the Name : ")
        marks=int(input("Enter the Marks : "))
        while marks > 100 or marks < 0:
            marks = int(input("Invalid, enter again: "))
        students[name] = marks
        with open ("students.txt" , "w") as file :
                    for name , marks in students.items():
                        file.write(f"{name},{marks}\n")
        print("Student saved!")
            
        
    elif choice == "2":
        for name, marks in students.items():
            print(name, "got", marks)

    elif choice == "3":
        if len(students) == 0:
            print("No students yet")
        else:
            topper = ""
            highest = -1
            for name, marks in students.items():
                if highest < marks:
                    highest = marks
                    topper = name
            print("Topper =", topper, "\nHighest =", highest)

    elif choice == "4":
        break
    else:
         print("Wrong Choice")