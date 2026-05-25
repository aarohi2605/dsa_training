# # #Sorting

# # '''def bubbleSort(array):
# #     for i in range(len(array)-1):
# #         for j in range(len(array)-i-1):
# #             if array[j] > array[j+1]:
# #                 temp = array[j]
# #                 array[j] = array[j+1]
# #                 array[j+1] = temp
# #             print(array)
# #         print()
# # array = [64,34,25,12,22,11,90]
# # bubbleSort(array)'''

    
# # mylist = [5,7,8,3,7,8,9,2,3]
# # newList = []

# # for i in range(len(mylist)):
# #     count = 0
# #     key = mylist[i]
# #     j=i+1
# #     while j<len(mylist):
# #         if key==mylist[j]:
# #             newList.append(key)
# #         j = j+1
# # print(len(newList))


# #Insertion Sort

# array = [3,5,8,6,2]
# for i in range(1,len(array)):
#     key = array[i]
#     j = i-1
#     while j>=0 and array[j]>key:
#         array[j+1] = array[j]
#         j = j-1
#     array[j+1] = key
# print(array)

# #Selection Sort
array = [20,12,10,15,2]
for i in range(len(array)):
    min = i
    j =i+1
    while j<len(array):
        if array[j] < array[min]:

            min = j 
        j = j+1
    array[i],array[min]=array[min],array[i]
print(array)




    


