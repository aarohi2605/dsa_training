'''mytuple=("Aarohi","Ashish","Rahul","Sandip","Komal","Ankush","Rajesh",23,3,
         15,77,"Sandip")
print(mytuple)
print(type(mytuple))

mytuple[2]="Sumit" #not possible because tuple is immutable
print(mytuple)'''

'''init_tuple = ()
print(init_tuple.__len__())'''

'''init_tuple_a = ('a','b')
init_tuple_b = ('a','b')
print(init_tuple_a==init_tuple_b)'''

'''init_tuple_a = ('1','2')
init_tuple_b = ('3','4')
print(init_tuple_a + init_tuple_b)'''

         
'''l = [1,2,3]
init_tuple = ('Python',)*(l.__len__() -1[::-1][0])
print(init_tuple)'''

'''init_tuple = ('Python')*3
print(type(init_tuple))'''

'''init_tuple = (1,) *3
init_tuple[0] = 2
print(init_tuple)'''

'''init_tuple = ((1,2),) * 7
print(init_tuple)
print(len(init_tuple[3:8]))'''

'''mydict = {
    101: "Prashant",
 102: "Ashish",
 "103": "Mohini",
 "104":"Trivani",
 101:"Ashish",
 104:"Ashish"
}
print(mydict)'''


'''a = mydict[102]
print(a)'''

'''mydict[102] = "Peter"
print(mydict)'''

'''for x in mydict:
    print(x)'''

'''for x in mydict.values():
    print(x)'''

'''for x,y in mydict.items():
    print(x,y)'''


#adding a new key and value pair
'''mydict["mobile_no"] = 4644556799
print(mydict)'''

'''mydict.pop(101)
print(mydict)'''

'''a = {(1,2):1,(2,3):2,(4,5):3}
print(a[4,5])'''


'''a = {'a':1,'b':2,'c':3}
print(a['a','b'])'''


'''arr = {}
arr[1] = 1
arr['1'] = 2
arr[1] += 1
sum = 0
for k in arr:
    sum += arr[k]
    print(sum)'''

'''my_dict = {}
mydict[1] = 1
mydict['1']=2
mydict[1.0] = 4
print(mydict)
sum = 0
for k in my_dict:
    sum += mydict[k]
print(sum)'''

 
'''mydict = {}
mydict[(1,2,4)] = 8
mydict[(4,2,1)] = 10
mydict[(1,2)] = 12
sum =0
for k in mydict:
    sum+=mydict[k]
print(sum)
print(mydict)'''


'''box = {}
jars = {}
crates = {}
box['biscuit'] = 1
box['cake'] = 3
box['jam'] = 4
crates['box'] = box
crates['jars'] = jars
print(len(crates[box]))'''

'''dict = {'c':97,'a':96,'b':98}
for _ in sorted(dict):
    print(dict[_])'''

'''rec = {"name":"Python","Age":"20"}
r=rec.copy()
print(id(r))
print(id(rec))
print(id(r) == id(rec))'''

'''rec = {"Name":"Python","Age":"20","Addr":"N1"}
id1 = id(rec)
print(id1)
del rec
rec = {"Name":"Python","Age":"20","Addr":"N1"}
id2 = id(rec)
print(id2)
print(id1 == id2)'''

#find the max value
'''val = {"A":50,"B":30,"C":70}'''


#find the key with min value
'''val = {"X":20,"Y":10,"Z":30}'''

#Count frequency of elements in a given list
'''input : {1,2,2,3,4,3,5}  '''      #use count function


'''num = 123
a = num % 10 #a=3
num = num//10 # num=12
b = num % 10 #b=2
c = num//10  #c=1
rev = a*100 + b*10 + c*1
print(rev)'''

'''num = 123456
a = num % 10 #a=6
num = num//10 #num=12345
b = num % 10 #b=5
num = num//10 #num=1234
c = num%10 #c=4
num=num//10 #num=123
d = num % 10 #a=3
num = num//10 # num=12
e = num % 10 #b=2
f = num//10  #c=1
rev = a*100000 + b*10000 + c*1000 + d*100 + e*10 + f*1
print(rev)'''

'''Amount = int(input("Please enter amount for withdraw :"))
print("100 notes=",Amount//100)
print("50 notes=",Amount//50)
print("20 notes=",((Amount%100)%50)//20)
print("10 notes=",(((Amount%100)%50)%20)//10)
print("5 notes=",((((Amount%100)%50)%20)%10)//5)'''

'''Amount = int(input("Please enter amount for withdraw :"))
print("100 notes=",Amount//100)
print("50 notes=",(Amount%50)//50)
print("20 notes=",((Amount%100)%50)//20)
print("10 notes=",(((Amount%100)%50)%20)//10)
print("5 notes=",((((Amount%100)%50)%20)%10)//5)
print("2 notes=",(((((Amount%100)%50)%20)%10)%5)//2)
print("1 notes=",((((((Amount%100)%50)%20)%10)%5)%2)//1)'''

#Maximum Consecutive Ones:
#Input:[1,1,0,1,1,1,0,1,1,1,1]
#Output:4

'''num = [1,1,0,1,1,1,0,1,1,1,1]
count ='''


#Count Substrings in a string:
#Input: abababab and ab
#Output: 4


#While loop
'''i=1
while i<=5:
    print(i)
    i+=1'''

#Function
'''def hello(): #called function
    print("hello world")
hello() #calling function
hello()'''

'''def arithmatic(): #in python it is possible to return multiple values
    a=int(input("Enter value of a:"))
    b=int(input("Enter value of b:"))
    sum = a+b
    sub = a-b
    multi = a*b
    div = a/b
    return sum,sub,multi,div

#print(arithmatic())
result = arithmatic()
print("Arithmatic=",result)'''

'''def arithmatic(a,b): #in python it is possible to return multiple values
    
    sum = a+b
    sub = a-b
    multi = a*b
    div = a/b
    return sum,sub,multi,div
    result = arithmatic(5,5)
print("Arithmatic=",result)'''

#Keyword Argument
'''def credential(username,password): #keyword name and parameter name must be same
    if username==password:
        print("Login successfully")
    else:
        print("invalid credential")
credential(username="admin",password="admin")'''

#Default argument
'''def cityName(city="Pune"):
    print(city)
cityName("Nagpur")
cityName("Mumbai")
cityName()'''

#Variable Length Argument
'''def cityName(*name):
    print(name)
cityName("Nagpur","Delhi","Mumbai","Pune")'''

#modularity approach in function
import sys
def add():
    a = int(input("Enter value of A:"))
    b = int(input("Enter value of b:"))
    print(a+b)

def sub():
    a = int(input("Enter value of A:"))
    b = int(input("Enter value of b:"))
    print(a-b)

def multi():
    a = int(input("Enter value of A:"))
    b = int(input("Enter value of b:"))
    print(a*b)

def div():
    a = int(input("Enter value of A:"))
    b = int(input("Enter value of b:"))
    print(a/b)

while True:
    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        add()#calling function
    elif choice==2:
        sub()
    elif choice==3:
        multi()
    elif choice==4:
        div()
    elif choice==5:
        sys.exit()

        
    
    
    


    
