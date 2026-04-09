#list sorting
num=[1,3,2,4]
num.sort()
print(num)

#reverse sort
num.sort(reverse=True)
print(num)

#sorted
nums=[2,3,1,4,2]
new_list=sorted(nums)
print(nums)
print(new_list)

#sorting sring
names=["dada","pravi","avi","imran"]
names.sort()
print(names)

#custom sort
numbs=[10,2,30]
numbs.sort(key=lambda x:x%10)
print(numbs)

names=["dada","pravi","avi","imran"]
names.sort(key=lambda a:len(a))
print(names)

#tuple immutability
t=(1,2,3)
print(t[0])

l=list(t)
l[0]=10
t=tuple(l)
print(t)

#tuple unpacking
a,b,c=t
print(a,b)

#set operations
s1={1,2,3}
s2={3,4,5}
print(s1|s2)
print(s1.intersection(s2))
print(s1-s2)

s1.add(6)
print(set(s1))
s3=[1,2,2,3]
print(set(s3))
