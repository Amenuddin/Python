n=int(input())
ans=n*n
print(ans)


x=[]
for i in range(5):
    x.append(int(input()))
    i+=1

   
print(x)

num=[i for i in range(5)]
print(num)

#square of elements
sq=[a*a for a in range(5)]
print(sq)

#even elements
even=[n for n in range(5) if n%2==0]
print(even)

#odd elements
odd=[n for n in range(5) if n%2==1]
print(odd)

#prime elements
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

prime = [n for n in range(5) if is_prime(n)]
print(prime)

numbers=list(range(0,5,2))
print(numbers)

def is_prime(n):
    if(n<=1):
        return False
    for i in range(2,int(n**0.5)+1):
        if(n%i==0):
            return False
    return True
prime=[n for n in range(10) if is_prime(n)]
print(prime)

#uppercase
name=["dada","pravi"]
uppercase=[n.upper() for n in name]
print(uppercase)

#long word
words=["dada","avi","pravi","imran"]
long_word=[w for w in words if len(w)>3]
print(long_word)

#nested list
matrix=[[i*j for j in range(3)] for i in range(3)]
print(matrix)