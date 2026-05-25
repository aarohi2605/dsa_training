#Tower of Hanoi
import time
class Tower:
    def __init__(self):
        print("Welcome to Tower of Hanoi game")
        print()
        print("Given problem  A=[3,2,1]  B=[]   C=[]")
        print()
        print("Expected output A=[]   B=[]   C=[3,2,1]")
        self.A = []
        self.B =[]
        self.C= []

    def tower(self,item):
        self.A.append(item)
        time.sleep(3)
        print("A=",self.A)
        print("Items in tower A\n")

    def pass1(self):
        self.temp = self.A.pop()
        self.C.append(self.temp)
        time.sleep(3)
        print("A=",self.A   ,"   ",  "B=",self.B    ,"      ","C=",self.c)
        print("Pass one completed==========\n")

    def pass2(self):
        self.temp = self.A.pop()
        self.B.append(self.temp)
        time.sleep(3)
        print("A=",self.A   ,"   ",  "B=",self.B    ,"      ","C=",self.c)
        print("Pass one completed==========\n")

    def pass3(self):
        self.temp = self.C.pop()
        self.B.append(self.temp)
        time.sleep(3)
        print("A=",self.A   ,"   ",  "B=",self.B    ,"      ","C=",self.c)
        print("Pass one completed==========\n")

    def pass4(self):
        self.temp = self.A.pop()
        self.C.append(self.temp)
        time.sleep(3)
        print("A=",self.A   ,"   ",  "B=",self.B    ,"      ","C=",self.c)
        print("Pass one completed==========\n")

    def pass5(self):
        self.temp = self.B.pop()
        self.A.append(self.temp)
        time.sleep(3)
        print("A=",self.A   ,"   ",  "B=",self.B    ,"      ","C=",self.c)
        print("Pass one completed==========\n")

    def pass6(self):
        self.temp = self.B.pop()
        self.C.append(self.temp)
        time.sleep(3)
        print("A=",self.A   ,"   ",  "B=",self.B    ,"      ","C=",self.c)
        print("Pass one completed==========\n")
    
    def pass7(self):
        self.temp = self.A.pop()
        self.C.append(self.temp)
        time.sleep(3)
        print("A=",self.A   ,"   ",  "B=",self.B    ,"      ","C=",self.c)
        print("Pass one completed==========\n")
obj = Tower()
obj.tower(3)
obj.tower(2)
obj.tower(1)
obj.pass1()
obj.pass2()
obj.pass3()
obj.pass4()
obj.pass5()
obj.pass6()
obj.pass7()
    
    
    


    
