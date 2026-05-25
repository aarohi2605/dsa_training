'''mylist = ["prashant","Ashish","Komal","Ankush",77,"Sandip",60.52,"Prashant"]'''
'''print(mylist)
print(type(mylist)) #<List>
print(mylist[0]) #Prashant
print(mylist[1])  #Ashish
print(mylist[2])   #Komal
print(mylist[-1])
print(mylist[2:5])  #n=5,n-1=4
print(mylist[:5])
print(mylist[1:])
print(mylist[1:8:2])'''


'''mylist[2] = "Akshay"
print(mylist)'''

'''if "Ankush" in mylist:
    print("Yes, Ankush is available")
else:
    print("No, Ankush is not available")'''

'''mylist.append('harsh')#Append function always add the value on the top
mylist.append("Laxman")
print(mylist)'''

'''mylist.insert(3,"Sanket")#Insert function is used to add value on particular location
print(mylist)'''

'''mylist.remove("Sandip")
print(mylist) '''



'''newlist = mylist.copy() #Cloning
print(newlist)'''

'''mylist = [['Prashant','Jha'],['85.56'],[440022,"yyy"]]
print("Example of multidimensional list:")
print(mylist)
#print(mylist[row][col])
print(mylist[0][0])
print(mylist[0][1])
print(mylist[1][0])
print(mylist[2][0])
print(mylist[2][1])'''


'''list2 = [50,25,50,"Prashant"]
del list2[2]
#del list2'''

'''list2 = [50,25,50,"Prashant"]
list2.clear()
print(list2)'''

'''name="prashant"
print(name)
myname=list(name)
print(myname)'''

'''mylist=[44,22,77,0,9,88]
#mylist.sort()
mylist.sort(reverse=True)
print(mylist)'''

'''default sorting order for number is ascending order
default sorting order for string is alphabetical order'''

#alising means assigning one variable reference to another variable
'''mylist=[44,22,77,0,9,88]
newlist = mylist
print(id(mylist))
print(id(newlist))'''

'''mylist=[44,22,77,0,9,88]
for i in mylist:
    print(i)'''

#i/o = [0,1,4,0,2,5]
#o/p = [1,4,2,5,0,0]

'''list1=[0,1,4,0,2,5]
for i in list1:
    if i==0:
        list1.remove(i)
        list1.append(i)

print(list1)'''

#Q. Find the second largest element in an array.
#Logic:
#Sample Input:[7,3,9,2,8]

'''list2=[7,3,9,2,8]
list2.sort()
print(list2[-2])'''

'''a=[1,2,3,4,5,6,7,8,9]  #value error because there is no position left for 60
a[::2]=10,20,30,40,50,60
print(a)'''

'''a=[1,2,3,4,5]
print(a[3:0:-1])
#o/p [4,3,2]'''

'''arr = [[1,2,3,4],
       [4,5,6,7],
       [8,9,10,11],
       [12,13,14,15]]
for i in range(0,4):
    print(arr[i].pop())
#o/p 4,7,11,15'''

'''fruit_list1 = ['Apple','berry','cherry','papaya']
fruit_list2 = fruit_list1
fruit_list3 = fruit_list1[:]
fruit_list2[0] = 'Guava'
fruit_list3[1] = 'Kiwi'

sum=0
for ls in (fruit_list1,fruit_list2,fruit_list3):
    if ls[0] == 'Guava':
        sum += 1
    if ls[1] == 'Kiwi':
        sum += 20
print(sum)'''

'''A = [1,2,3]
B = [2,3,4]
C = [3,4,5]

for i in A:
    if i in B and i in C:
        print(i)'''

'''mylist = []
N = int(input("Enter the value of N:"))
for i in range(N):
    val = int(input("Enter the value:"))
    mylist.append(val)
#print(mylist)
sum = 0
for i in range(len(mylist)-1):
    if i+1 in range(len(mylist)):
        sum+=abs(mylist[i]-mylist[i+1])
print(sum)'''

#Find max value from each row
'''mylist =[[100,198,333,323],
         [122,232,221,111],
         [223,565,245,764]]
newlist=[]
for i in range(3):
    j=0
    max = mylist[i][j]
    for j in range(4):
        c_max = mylist[i][j]
        if max < c_max:
            max = c_max
    newlist.append(max)

print(newlist)'''


    

name = 'Prashant*is*a*good*programmer'
newname=''
val=''
for i in name:
    if i !='*':
        newname += i
    else:
        val+=i
print(newname)
print(str(val+newname))





    







