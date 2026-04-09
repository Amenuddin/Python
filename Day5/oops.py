#inheritance
from abc import ABC,abstractmethod
class A:
    x=200
    def __init__(self):
        print("A's constructor")

    def dis(self,a,b):
        self.a=a
        self.b=b
        print(self.a)
        print(self.b)


class B(A):
    x=300
    def __init__(self):
        super().__init__()
        print("B's constructor")

    def dis(self,a,b):
        self.a=a
        self.b=b
        print(self.a)
        print(self.b)
        print("method in B")
        print(self.x)
        print(super().x)

obj=B()
obj.dis(int(input()),int(input()))

#abstract class

class AB():

    @abstractmethod
    def m1(self,a,b):
        pass

class C(AB):

    def m1(self,a,b):
        print(a,b)
c=C()
c.m1("dada"," bhai")

#encapsulation

class D:
    __x=None
    _y=None
    def __init__(self,x,y):
        self.__x=x
        self._y=y

    def set_x(self,x):
            self.__x=x

    def get_x(self):
            return self.__x
    
d=D(10,50)
d.set_x(20)
print(d.get_x(),d._y)
