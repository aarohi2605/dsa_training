# # # class Name:
# # #     age = 30 #data member
# # #     def display(self):  #method  #self is the first deult argument of class
# # #         print("Hello World")
# # # #object is the reference variable
# # # obj = Name()
# # # print(obj.age)
# # # obj.display()

# # class Student:
# #     def __init__(self):
# #         self.name = "Aarohi"
# #         self.age = 22
# #     def display(self):
# #         print("Name=",selfname)
# #         print("Age=",self.age)
# # stuObj = Student()
# # print(stuObj)

# class Message:
#     def __init__(self):
#         print("I am a constructor")

#     def shows(self):
#         print("Class program")

# obj = Message()
# obj.shows()

#parameterize constructor
class StudentInfo:
    def __init__(self,name,age,roll_no):
        self.Name = name
        self.Age = age
        self.RollNo = roll_no

    def displayStudentInfo(self):
        print("Name=", self.Name)
        print("Age=",self.Age)
        

studentObj = StudentInfo("Prakash",34,101)
studentObj.displayStudentInfo()
    
