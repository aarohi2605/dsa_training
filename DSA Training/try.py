# import csv
# f = open('employee.csv','a')
# a = csv.writer(f)
# empid = int(input("Enter employee id:"))
# empname = input("Enter employee Name:")
# age = int(input("Enter employee age:"))
# a.writerow([empid,empname,age])
# print("File has created")

import csv
f = open('employee2.csv','a')
a = csv.writer(f)
studentid = int(input("Enter student id:"))
studentname = input("Enter student Name:")
maths = int(input("Enter Maths marks:"))
phy = int(input("Enter Physics marks:"))
chem = int(input("Enter Chemistry marks:"))
total = maths+phy+chem
per = total/3
def result():
    if maths>=40 and phy>=40 and chem>=40:
        print("Pass")
    else:
        print("Fail")




a.writerow(["studentid","studentname","maths","phy","chem","total","per"])

a.writerow([studentid,studentname,maths,phy,chem,total,per,result])
print("File has created")