# def factorial(num):
#     if num<=1:
#         return 1
#     return num * factorial(num-1)
# print(factorial(4))

def capitalizeFirst(arr):
    result = []
    if len(arr)==0:
        return result
    
    result.append(arr[0][0].upper() + arr[0][1:])
    return result + capitalizeFirst(arr[1:])

print(capitalizeFirst(['car','taco','banana']))

    