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


    
marks_list = []

n = int(input("how many students: "))
for i in range(n):
    x = int(input("Enter marks"))
    while x > 100 or x < 0:
        x = int(input("Invalid, enter again: "))
    marks_list.append(x)
    get_grades(x)


print (marks_list)
print ("Length: ",len(marks_list))
print ("SUM :",sum(marks_list))
print ("Highest :", max(marks_list))
print ("Average : ", sum(marks_list)/n)
print ("Lowers: ", min(marks_list))