#class vs object
#class=blue print(design)
#object=real world instance created from class
#eg:class=car design object= your actual car
class Car:
    pass
c1=Car()

class student:
    pass
s1=student()

class mobile:
    pass
m1=mobile()

class school:
    pass
s1=school()

class A:
    pass
a=A()

#init and itself
# __init__=constructor(runs automatically when object is created)
# self=refers to current object
class A:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print(self.name,self.age)
a=A("John",25)

class B:
    def __init__(self,bike,cc):
        self.bike=bike
        self.cc=cc
        print(self.bike,self.cc)
b=B("Gixxer",155)

#class vs instance variable
class A1:
    a1=10;
    def __init__(self,a,b):
        self.a=a
        self.b=b
        
        print(self.a1)
        print(self.a,self.b)
a1=A1(20,30)

class B1:
    b1="dada"
    def __init__(self):
        print(self.b1)
b1=B1()

#methods
#function inside the class are called methods
#types
#1.instance method
#2.class method
#3.static method

class Dog:
    def bread(self):
        print("german")
        

x=Dog()
print(x.bread())
        #A obj=new A()
        #obj=A()
class Veg:
    def leafy(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
        return self.a+" "+self.b+" "+self.c
veg=Veg()
print(veg.leafy("kottimeer","podina","karvapaku"))

#bank account class
#balance->variable
#deposit->method
#withdraw->method

class Bank:
    def __init__(self,name,bal):
        self.name=name
        self.bal=bal

    def dep(self,amount):
        self.bal+=amount
        print("Deposited:",amount)
        print("New Balance:",self.bal)

    def withdraw(self,amount):
        if amount<=self.bal:
            self.bal-=amount
            print("Withdrawn:",amount)
            print("New Balance:",self.bal)
        else:
            print("Insufficient balance")

    def __str__(self,name,bal):
        return f"{self.name}:{self.bal}"
    
    
acc1=Bank(input("enter account holder name: "),int(input("enter balance: ")))


while True:
    choose=input("enter 1 to deposit, 2 to withdraw, 3 to check balance, 4 to exit: ")
    if choose=="1":
        amount=int(input("enter amount to deposit : "))
        acc1.dep(amount)
    elif choose=="2":
        amount=int(input("enter amount to withdraw : "))
        acc1.withdraw(amount)
    elif choose=="3":
        print(acc1)
    elif choose=="4":
        break
    else:
        print("Invalid choice")
