# print(2+2)
# print("2"+"2")#Concatenation
# a = int(input("Enter the first number:"))
# b = int(input("Enter the second number:"))
# print(a+b)

#Logical Error because the input function taking all values as a string
#solution = type casting

#int() used to convert in integer 3.14=int= 3
# print(int(3.14))
# print(int(10+5j))
# print(int(True)) #1
# print(int(False)) #=0
# print(int("4.22"))
# print(int("4"))

#we cannot convert complex value to float
#cannot convert string name to float

print(float(3))
#print(float(50+2j))
print(float(True))
print(float(False))
print(float(4.22))
print(float("4"))

'''print(complex(3))
print(complex(12.5))
print(complex(True))
print(complex(False))
print(complex("5"))
print(complex("5.6"))
#print(complex("name"))
print(complex(5,-6))
print(complex(True,False)) '''

'''print(bool(0)) #False
print(bool(15)) #True
print(bool(3.14)) #True
print(bool(0.0))  #False
print(bool(1+2j))  #True
print(bool(0+0j))  #False

print(bool(-1)) #True
print(bool(False))
print(bool(True))
print(bool("")) #False'''


#simple if
'''a = int(input("Enter any single digit:"))  #it will check each statement
if a>0:
    print("positive number")
if a<0:
    print("Negative number")
if a==0:
    print("zero")'''

'''day = str(input("Enter your day name:"))
if day=="SATURDAY" or day=="saturday" or day=="SUNDAY" or day=="sunday" or day=="Saturday" or day=="Sunday":
    print("Weekend")

else:
    print("Working Day")'''

'''per = 65
if per>=65:
    print("Grade A")
elif per <=65 and per>=50:
    print("Grade B")
else:
    print("Fail")'''



 #ord function is used to convert the value into ASCII code

'''chr = ord(input("Enter any one character :"))
          
if chr>65 and chr<=90:
    print("Upper case")

if chr>=65 and chr<122:
    print("Lower case")
if chr>=48 and chr<=57:
    print("Digit")
else:
    print("Special Symbol")'''

#identity operator(address comparison)
'''math = 50
chem = 50
print(math is chem)'''

'''for i in range(5): #i=0  #print values from 0 to less than 5
    print(i)'''

'''for i in range(2,11): #i=2   #values from 2 to 10
    print(i)'''

'''for i in range(2,11,2): #i=2    
    print(i)'''
#for(intialization; condition; inc/dec)
'''for i in range(5,0,-1): #i=5
    print(i)'''

'''for i in range(1,11): #i=1
    print(i*2)'''

'''for i in range(1,11):
    print(i*2, "" , i*3, "" , i*3, "" , i*4, "", i*5,"", i*6,"",i*7,"",i*8,"",i*9,"",i*10) 
print("--------------------------------")
for i in range(1,11):
    print(i*11, "" , i*12, "" , i*13, "" , i*14, "", i*15,"", i*16,"",i*17,"",i*18,"",i*19,"",i*20) '''

'''math = int(input("Maths:"))
phy = int(input("Physics:"))
chem = int(input("Chemistry:"))
tot = math+phy+chem
print("Total",tot)
per = tot/3
print("percentage",per)
if math>=40 and phy>=40 and chem>=40:
    print("Pass")
else:
    print("Fail")
gender = input("Enter your gender M/F :")
if per>=65 and gender=="F":
    print("Eligible for placement")
else:
    print("Not eligible for placement")'''

'''for i in range(1,5): #terminate the loop
    if i==3:
        break
    print(i)'''
    
'''for i in range(1,5): #next iteration
    if i==3:
        continue
    print(i)'''
#zip() we can take multiple range function inside zip()
# for i,j in zip(range(1,6), range(5,0,-1)):
#      if i==3 and j==3:
#         continue
#      print(i,"",j)   
    



   





 


    



      
      
      
      
