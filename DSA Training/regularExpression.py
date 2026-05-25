# # import re
# # count = 0
# # pattern = re.compile("Operators")

# # matcher  = pattern.finditer("An operator is a symbol or keyword that instructs a computer or mathematical system to perform a specific action on values (operands) to produce a result.Operators act as the building blocks for creating expressions and logic in languages like Python, JavaScript, and C++.Types of OperatorsHere are the primary categories of operators commonly used:Arithmetic Operators: Perform math calculations.Examples: Addition (\(+\)), Subtraction (\(-\)), Multiplication (\(*\)), Division (\(/\)), and Modulus (\(\%\)).Relational/Comparison Operators: Compare two values and evaluate to a boolean (True or False).Examples: Equal to (\(==\)), Greater than (\(>\)), Less than (\(<\)).Logical Operators: Combine multiple conditions.Examples: Logical AND (\(\&\&\)), Logical OR (\(||\)), and NOT (\(!\)).Assignment Operators: Assign values to variables.Examples: Equal to (\(=\)), Plus-Equal (\(+=\)), and Minus-Equal (\(-=\)).")
# # for i in matcher:
# #     count+=1
# #     print(i.start(),"...",i.end(),"...",i.group())
# # print("The number of occurences:",count)

# import re
# count = 0
# matcher = re.finditer("Hi","HiHiHiHi")

# for i in matcher:
#     count += 1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurences:",count)

# import re
# obj = input("Enter any character:")
# objmatch = re.finditer(obj,"a7b @k9z")
# for match in objmatch:
#     print(match.start(),"...",match.end(),"...",match.group())

# import re
# a = input("Enter string to perform match operation:")
# mtch = re.match(a,"python is very important language")
# print(mtch)
# if mtch!=None:
#     print("Match found at beginning level")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("there is no match at beginning level")


# import re
# a = input("Enter string to perform match operation:")
# mtch = re.match(a,"python is very important language")
# print(mtch)
# if mtch!=None:
#     print("Match found")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("Full match not found")

# Full match only returns true when entire line is found otherwise it will return match not found

#valid gmail or not

# import re
# s = input("Enter Mail Id:")
# m = re.fullmatch("\w[a-zA-Z0-9_.]*@gmail[.]com",s)
# if m!=None:
#     print("Valid E-Mail Id")
# else:
#     print("Invalid E-Mail Id")

# import re
# mo = input("Enter Mobile No")
# obj = re.fullmatch("[0-9]\d{9}",mo)
# if obj!=None:
#     print("Valid mobile number")
# else:
#     print("Invalid mobile number")

#()search function
# import re
# a = input("Enter string to perform match operation:")
# mtch = re.search(a,"python is very important language")
# print(mtch)
# if mtch!=None:
    
#     print(mtch.start()," ",mtch.end()," ",mtch.group())
# else:
#     print("There is no matching anywhere")


#findall() function
# import re
# mtch = re.findall('[A-Z]',"abch3hdh5bk7ZQ$&")
# print(mtch)

#sub() function
# import re
# obj = re.sub('[a,z]','*','2345 ABCD habc deff')
# print(obj)

#subn() function
# import re
# obj = re.subn('[0,7]','@','ab3gd6nk17')
# print(obj)
# print("the string is=",obj[0])
# print("the number of replacement is=",obj[1])


# import re
# f = open('file.txt','r')

# b = input("Enter string to perform match operation:")
# mtch = re.search(b,'f')
# print(mtch)
# if mtch!=None:
       
#     print(mtch.start()," ",mtch.end()," ",mtch.group())
# else:

#     print("There is no matching anywhere")

import os,sys
fname = input("Enter file name:")
if os.path.isfile(fname):
    print("File exists:",fname)
    f=open(fname,"r")

else:
    print("file does not exist:",fname)
    sys.exit(0)
lcount = wcount = ccount =0
for line in f:
    lcount=lcount+1
    ccount=ccount+len(line)
    words=line.split()
    wcount=wcount+len(words)
print("The number of lines:",lcount)
print("The number of words:",wcount)
print("The number of characters:",ccount)