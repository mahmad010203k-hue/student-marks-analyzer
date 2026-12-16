import os
def get_grades(marks):
    if marks > 100 or marks < 0 :
        print ("Invalid number")
    elif marks >= 80 :
        print("Grade : A+")
    elif marks >= 60 :
        print ("Grade : B+")
    elif marks >= 50 :
        print ("Grade : C+")
    else :
        print ("FAIL")
N=int(input("How many students are there? "))
students = {} 

if os.path.exists("students.txt"):
    with open("students.txt", "r") as file:
        for line in file:
            name,marks = line.strip().split(",")
            students[name]= int(marks)
for i in range(N):
    name=input("Enter the Name : ")
    marks=int(input("Enter the Marks : "))
    while marks > 100 or marks < 0:
            marks = int(input("Invalid, enter again: "))
    students[name]=marks
for name,marks in students.items():
    print (name , "got ",marks)
    get_grades(marks)

with open ("students.txt" , "w") as file :
    for name , marks in students.items():
        file.write(f"{name},{marks}\n")

topper = ""
highest = -1 
for name, marks in students.items():
    if marks > highest:
        highest = marks
        topper = name
print ("Topper = ", topper ,"\nHighest = ", highest)

lowest = 101 
lowest_name = ""
for name,marks in students.items():
    if marks < lowest:
        lowest = marks 
        lowest_name = name
print ("Name of Lowest Student: ",lowest_name, "\nLowest number = ",lowest)    

