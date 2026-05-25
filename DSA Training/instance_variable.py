# # class New:
# #     def __init__(self):
# #         self.a=10
# # obj1 = New()
# # obj2 = New()
# # obj3 = New()
# # obj1.a = 20
# # print(obj1.a)
# # print(obj2.a)
# # print(obj3.a)

# class New :
#     a=10
#     def __init__(self):
#         self.name = "Prashant"
# obj1 = New()
# obj2 = New()
# obj3 = New()
# New.a = 50
# print(obj1.a)
# print(obj2.a)
# print(obj3.a) 

class College:
    collegename = "Modern College" #static variable(1 memory)
    def __init__(self):
        self.studentName = "prashant"

    principal = College()
    teacher = College()
    accountant = College()
    print("principal=",principal.collegename,"...",principal.studentname)
    print("teacher=",teacher.collegename,"...",teacher.studentname)
    print("accountant=",accountant.collegename,"...",accountant.studentname)
    College.collegename="HBD"
    principal.studentname = "Prashant Jha"
    print("principal=",principal.collegename,"/",principal.studentname)
    print("teacher=",teacher.collegename,"/",teacher.studentname)
    print("accountant=",accountant.collegename,"/",accountant.studentname)


