
# try:
#     a = int(input("Enter first number:"))
#     b = int(input("Enter second number:"))

#     print(a/b) #Divide by zero exception

# except ZeroDivisionError:
#     print("Can't divide by zero")
# except ValueError:
#     print("Enter only integer value:")
# # except:
# #     print("ABC")

# else:
#     print("Everything is ok")

# finally:
#     print("I always executed")


import logging
logging.basicConfig(filename="newfile.txt",level=logging.DEBUG)
try:
    a = int(input("Enter first number:"))
    b = int(input("Enter second number:"))
except(ZeroDivisionError,ValueError)as message:
    print(message)
    logging.exception(message)
print("Logging level is setup. Check 'newfile.txt' for Log details")
