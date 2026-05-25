#Time Complexity
'''def findBiggestNumber(sampleArray):
    biggestNumber = sampleArray[0]           #O(1)
    for index in range(1,len(sampleArray)): #==========O(N)
        if sampleArray[index] > biggestNumber:   #==========O(1)
            biggestNumber = sampleArray[index]     #O(1)
    print(biggestNumber)   #O(1)

sampleArray = [5,7,9,2,3,4]    #O(1)
findBiggestNumber(sampleArray)  #O(1)
    
            

#O(1)+O(1)+O(1)+O(1)+O(1)+O(1)+O(N)=O(N)'''

'''def linearSearch(array,target):
    for i in range(len(array)):
        if array[i] == target:
            return i
        return -1

array = [1,2,3,4,8,7,9]
target = 7
linearSearch(array,target)
if result==-1:
    print("Target value not found")
else:
    print("Element found at index",result)'''



#Removing spaces from the string
#1. rstrip()==> To remove spaces at right hand side
#2. lstrip()==> To remove spaces at left hand side
#3. strip()==> To remove spaces at both side

'''city = input("Enter your city Name:")
scity=city.strip()
if scity=='Hyderabad':
    print("Hello Hyderabadi")
elif scity=='Chennai':
    print("Hello Madrasi")
elif scity=='Bangalore':
    print("Hello Kannadiga")
else:
    print("Your entered city is invalid")'''






