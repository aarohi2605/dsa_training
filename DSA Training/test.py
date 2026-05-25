# # # # # print("Hello World")

# # # # # def func(value,values): #[44,2,3]
# # # # #     var = 1
# # # # #     values[0] = 44
# # # # # t = 3
# # # # # v =[1,2,3]
# # # # # func(t,v)
# # # # # print(t,v[0]) #Ans:- 3 44

# # # # # def f(i,values = []):
# # # # #     values.append(i)
# # # # #     print(values)
# # # # # f(1)
# # # # # f(2)
# # # # # f(3)

# # # # #While loop
# # # # '''i=1
# # # # while i<=5:
# # # #     print(i)
# # # #     i+=1'''

# # # # #Write a program to access each variable in forward and backward direction by using while loop
# # # # # s = 'Learning python is very easy'
# # # # # n = len(s)

# # # # # i=0
# # # # # print("Forward Direction")
# # # # # while i<n:
# # # # #     print(s[i],end='')
# # # # #     i+=1
# # # # # print()
# # # # # i=-1
# # # # # print("Backward Direction")
# # # # # while i>-n:
# # # # #     print(s[i],end='')
# # # # #     i=i-1


# # # # str = "abcdfigerj abcdfiger"
# # # # for i in range(len(str)):
# # # #     if str[i]==' ':
# # # #         print(str[i-1])


# # # v = ['a','e','i','o','u']
# # # w=input("Enter the word where we will search the vowels:")
# # # found=[]
# # # for i in w:
# # #     if i in v:
# # #         if i not in found:
# # #            found.append(i)
# # # print('Found vowels:',found)
# # # print('Unique vowels',len(found),'from the given word:',w)
    
# # '''x,y,z = map(int,input().split()) #check
# # mylist = []
# # for i in range(x):
# #     a=int(input())
# #     mylist.append(a)

# # for j in mylist:
# #     if j>=y and j<=z:
# #         print(j,end='')'''

# # import datetime
# # #datetime formatting
# # date = datetime.datetime.now()
# # print("It's now:{:%d/%m/%y %H:%M:%S}",format(date))

# # x=['A','B','C']
# # y=['a','b','c']
# # z=[1,2,3,4]
# # print(x==y)
# # print(x==z)
# # print(x!=z)

# # val = [2**i for i in range(1,5)] #1,2,3,4,5
# # print(val)

# # s = [i*i for i in range(1,11)]
# # print(s)

# # squares = {x:x*x for x in range(1,6)}
# # cube = {x:x*x*x for x in range(1,6)}
# # print(squares)
# # print(cube)

# # doubles={x:2*x for x in range(1,6)}
# # print(doubles)

# # a,b = [int(x) for x in input("Enter 2 numbers:").split()]
# # print("Product is:",a*b)

# # a,b,c = [float(x) for x in input("Enter 3 float numbers:").split(',')]
# # print("Ths Sum is",a+b+c)

# # using else block
# mycart = [10,20,800,60,70]
# for item in mycart:
#     if item>400:
#         print("This is not in my budget")
#         continue
#     print(item)
# else:
#     print("You have purchased everything")


# while True:
#     username = input("Enter username:")
#     password = input("Enter password:")   
#     if username == 'admin' and password =='admin':
#         print("login")
#         break
#     else:
#         print("Invalid")



#Reverse each word in a string :
#I/O "Hello World"
#O/P "olleH dlroW"




    
# word = "Hello World"
# print(word)
# print(word[::-1])

#Check for valid parenthesis
# Input : ({()})
#input = "({()})"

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

#count the duplicates
num = [4,3,2,7,8,2,1,5,5]
new  = []
count = 0

for i in num:
    
    if i in new:
        count+=1
print(count)

#Sort dictonary by key or value:
#Sample Input : {"C":3,"B":2,"A":1}
#Output : (Ascending by key):{}"A":1,"B":2,"C":3}
#(Descending by key):{"C":3,"B":2,"A":1}


#find the first non-repeating character in a string
#Input = "leetcode"
#Output = "l"

# word = "leetcode" # newword =""
# for i in range(len(word)):

# When the main problem can be divided into similar sub-problem then we use recursion
#Recursion uses the stack memory
#Comparison between recursion and iteration in terms of time complexity

#Array Rotation
#Q. Rotate an array to the right by given number of times
    

list1=[0,0,1,2,0,3,0,0,4]
for i in list1:
    if i==0:
     
     list1.remove(i)
    while i!=0:
       break

       

print(list1)
    
       


       
       
       

