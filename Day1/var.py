# Variables
# Integer
a=10
b=20
c=a+b
print(c)
#float
price=40.000
print(price)
# String
name="dada"
print(name)
# Boolean
is_valid=True
print(is_valid) 
#complex
z=3+5j
print(z)

#list
fruits=["apple","banana","mango"]
print(fruits)

#tuple
veg=("carrot","tomato","potato")
print(veg)

#range
for i in range(5):
    print(i)

#dict
bike={"gixxer":"blue","price":200000}
print(bike)

#set
flowers={"rose","lilly"}
print(flowers)

#frozenset
frozen_flowers=({"lotus","sunflower"},{"gulab"})
print(frozen_flowers)

#bytes
b=b"hello"
print(b)

#bytearray
ba=bytearray(5)
print(ba)

#meamoryview
mv=memoryview(ba)
print(mv)

#none
n=None
print(n)

#typecasting
x=int(2.4)
print(x)

name=str(500)
print(name)

print(type(name))

#f-string
price=35
#txt="the price is "+price
txt1=f"the price is {price}"
txt2=f"the price is {price:.2f}"
print(txt1)
print(txt2)
