# # # mylist = [5,7,2,3,4,7,8,2,3,3]
# # # newdict = {}
# # # for i in range(len(mylist)):
# # #     count = 0
# # #     key = mylist[i]
# # #     j = 1
# # #     while j<len(mylist):
# # #         if key == mylist[j]:
# # #             count+=1
# # #         j = j+1
# # #     if count>1:
# # #         newdict[key]=count
# # # max = newdict
# # # print(max)

# # areas = [79,77,54,81,48,34,25,16]

# # newlist = []
# # for i in range(len(areas)):
# #     count = 0
# #     if areas[i]/x == x:
# #         count+=1
# # print(newlist)

# fruit= {}
# def addone(index):
#     if index in fruit:
#         fruit[index]+=1
#     else:
#         fruit[index]=1
# addone('Apple')
# addone('Banana')
# addone('apple')
# print(len(fruit))

#Write a program to accept student name and marks from the keyboard
#and creates a dictionary . Also display student marks by taking student name
n = int(input("Enter the number of students:"))
d= ()
for i in range(n):
    name = input("Enter the Student Name:")
    marks = input("Enter student marks:")
    d[name]=marks

while True:
    name = input("Enter student name to get marks:")
    marks = d.get(name,-1)
    if marks ==-1:
        print("Student not found")
    else:
        print("the marks of", name ,"are", marks)
    option = input("Do you want to find another student marks[Yes/No]")
    if option == "No":
        break
    print("Thanks for using this application")
