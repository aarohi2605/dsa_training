'''name = "prashant jha"
print(name[0])
print(name[1])
print(name[-1])
print(name[:5])
print(name[0:5])
print(name[1:])
print(name[:5])
print(name[:])
print(name[1:8:2])
print(name[::-1])'''

'''s="Python is high level Programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())'''

'''name = "prashant"
sal = 5000
age = 28
print("{} sal is {} age is{}".format(name,sal,age))
print("{0} sal is {1} age is {2}".format(name,sal,age))
print("{x} sal is {y} age is {z}".format(x=name,y=sal,z=age))
A=1
print(f"{A} is a good boy")'''

'''name = "prashant"
for i in name:
    print(i)'''

'''name = "prashant"
newname = ""
for i in name:
    if i not in newname:
        newname += i
print(newname)'''

'''name = "prashant"
newname = ""
N = len(name)
for i in range(N-1,-1,-1):
    
        newname += name[i]
print(newname)'''

'''name = "racecar"
newname = ""
N = len(name)
for i in range(N-1,-1,-1):
    
        newname += name[i]
#print(newname)
if newname==name:
    print("Palindrome")
else:
    print("Not palindrome")'''

'''name = "racecar"
print(name)
print(name[::-1])
if name == name[::-1]:
    print("palidrome")
else :
    print("Not palindrome")'''

'''vowels = ['a','e','i','o','u']
name = "hello"
cons = 0
vow = 0
for i in name:
    if i in vowels:
        vow+=1
    else:
        cons+=1
print(vow)
print(cons)'''
    
    

#Anagrams = equal and same characters
#input = "listen" and "silent"
#output = anagrams

#count words in a string

#Bodmas
'''a=50
b=30
c=20
d=10
print((a+b)*c/d)
print((a-b)*(c/d))
print(a+(b*c)/d)'''

'''chr = gasgg54@dfh*/v
count = 0
z = ord(i)
print(z)

if z>=65 and z<122:
    continue
if z>=48 and z<=57:
    continue
for i not in '''




'''sen = "this is a test"
print(sen.title())'''

'''print('aarohi2605'.isalnum())
print('prashantjha'.isalpha())
print('777f'.isdigit())

print('sdsdsdsd'.islower())
print(''.islower())
print('PRASHANTj'.isupper())
print('My Name Is Aarohi'.istitle())
print(''.istitle())
print(''.isspace())
print("Hello".startswith("He"))
print("Hello".endswith("lo"))'''

'''for i in range(1,4):
    for j in range(1,4):
        print(i,end = " ")
    print()'''

'''n=int(input("Enter the number of rows:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(chr(64+i),end=" ")
    print()'''

'''n=int(input("Enter the number of rows:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(4,end=" ")
    print()'''


'''n=int(input("Enter the number of rows:"))
for i in range(1,n+1):

    for j in range(1,n+2-i):
        print(chr(64+j),end=" ")
    print()'''

'''import time
n=int(input("Enter the number of rows:"))
for i in range(1,n+1):
    print(" "*(n-1),end=" ")
    for j in range(1,i+1):
        time.sleep(3)
        print("*",end=" ")
        
    print()'''

#input=[1,2,3,4]
#output=[24,12,8,6]




#input=aaabbbbccceeeee
#output=a3b4c3e5

'''name = 'aaabbbbccceeeeffggg'
newname = {}
for i in range(len(name)):
    key = name[i]
    count = 0
    for j in range(len(name)):
        if key==name[j]:
            count += 1
    newname[key] = count
for i,j in newname.items():
    print(i,j,sep=' ',end=' ')'''

'''salary = int(input("Enter your salary:"))
rating = int(input("Enter your performance appraisal rating:"))
increment = 0
if rating>=1 and rating<=3:
    increment = salary*10/100
elif rating>=3.1 and rating<=4:
    increment = salary*30/100
elif rating>=4.1 and rating<=5:
    increment = salary*40/100
else:
    print('invalid rating')
print('incremented Salary:',increment+salary)'''


basicSalary = 20000
HRA = basicSalary*20/100
TA = basicSalary*30/100
DA = basicSalary*45/100
print("HRA:",HRA)
print("TA:",TA)
print("DA:",DA)




 









