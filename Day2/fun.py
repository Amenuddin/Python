def greet():
    print("Hello!")

greet()

#add function
def add(a,b):
    print(a+b)

add(2,4)

def sub(a,b):
    print(a-b)

sub(int(input()),int(input()))

#return value
def mul(a,b):
    return a*b
print(mul(int(input()), int(input())))

#inner function
def outfun(a,b):
    def infun(c,d):
        print("inner function")
    infun(int(input()),int(input()))

outfun(8,8)