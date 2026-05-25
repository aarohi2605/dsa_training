# class Student:
#     def get_personal_detail(firstname,lastname):
#         print("Your personal details=",firstname,lastname)

#     def  contact_detail(mobil_no,rollno):
#         print("Your contact detail=",mobil_no,rollno)

# Student.get_personal_detail("Prashant","Jha")
# Student.contact_detail(945679285,101)
    
# #destructor -> deallocate the allocated resources

# # Single Level Inheritance
# class College:
#     def college_name(self):
#         print("Modern College")

# class Student(College):
#     def student_info(self):
#         print("Name : Prashant Jha")
#         print("Branch: Mechanical")
# obj = Student()
# obj.college_name()
# obj.student_info()

#Multilevel Inheritance
# class College:
#     def college_name(self):
#         print("Modern College")

# class Student(College):
#     def student_info(self):
#         print("Name : Prashant Jha")
#         print("Branch: Mechanical")

# class Exam(Student):
#     def subject(self):
#         print("Subject1: DBMS")
#         print("Subject2: Artificial Intelligence")
#         print("Subject3: OS")
# obj = Exam()
# obj.college_name()
# obj.student_info()
# obj.subject()
        

#Multiple Inheritence
# class subMarks:
#     math = int(input("Enter paper marks of maths:"))
#     DE = int(input("Enter paper marks of DE:"))
#     English = int(input("Enter paper marks of English:"))
# class PracMarks:
#     cpract = int(input("Enter practical marks of c language:"))

# class Result(subMarks,PracMarks):
#     def total(self):
#         if self.math>=40 and self.DE>=40 and self.English>=40 and self.cpract>=40:
#             print("Pass")
#         else:
#             print("Fail")

# obj=Result()
# obj.total()

# class A:
   
#     def add(self):
#         print("I am parent")

# class B:
#     def add(self):


#Overloading
# class RBI:
#     def home_loan(self):
#         print("Home loan ROI = 8%")

#     def education_loan(self):
#         print("Education loan = 9%")

# class SBI:
#     def education_loan(self):
#         print("Education loan = 10%")
#         super().education_loan()

# obj = SBI()
# obj.education_loan()

#Overriding
class RBI:
    def __init__(self):
        print("Parent class constructor")
    
class SBI:
    def __init__(self):
        print("Child class Constructor")
        super().__init__

obj = SBI()


        



