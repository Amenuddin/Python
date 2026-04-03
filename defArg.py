def greet(name="dada"):
    print("hello "+name)

greet()

def power(x,y=2):
    print(x**y)
power(3,3)

def details(name="dada",age="24"):
    print("name "+name)
    print("age "+age)
details()    

def bill(total,tip=20):
    print("total",total)
    print("tip",tip)
    print("bill",total+tip)

bill(100)

#*args and **kwargs

def total(*num):
    print(sum(num))
total(1,2,3,4,5)

def show(*names):
    for n in names:
        print(n)
show("a","b","c")

def bikes(*bike):
    for n in bike:
        print(n)
bikes("gixxer","ktm")

def info(**data):
    print(data)
info(name="dada", age=24)

def display(**details):
    for k,v in details.items():
        print(k,v)
display(city="vijayawada",pin="521225")

def demo(*args,**kwargs):
    print(args)
    print(kwargs)
demo(2,3,a=4,b=5)

def demo1(*args,**kwargs):
    for n in args:
        print(n)
    for n in kwargs:
        print(n,kwargs(n))
demo(8,9,a=0,b=1)

#scope(LEGB Rule)
#local
def fun():
    x=10
    print(x)
fun()
#global
x=20
def fun():
    global x
    print(x)
fun()
#global modify
y=30
def func():
    global y
    y=50
    print(y)
func()
print(y)
#enclosing
def outer():
    x="out"
    def inner():
        print(x)
    inner()
outer()

#built-in
print(len("dada"))

#Lambda basics

add=lambda a,b:a+b
print(add(2,3))

add=lambda x,y:x*y
print(add(5,5))

sq=lambda a:a*a
print(sq(4))

even=lambda a:a%2==0
print(even(5))

nums=[(1,4),(2,3),(3,1)]
print(sorted(nums,key=lambda x:x[1]))

numss=[(1,3),(5,8),(5,6)]
print(sorted(numss,key=lambda x:x[1]))

num=[1,2,3]
print(list(map(lambda x:x*2,num)))