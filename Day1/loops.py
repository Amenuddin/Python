a=100
b=20
c=500
if a>b:
    
    if a>c:
        print(a)
    elif b>c:
        print(b)
    else:
        print(c)

#loops while
i=1
while i<5:
    print(i)
    if i==3:
        break
    i+=1

print("Loop ended")
j=0
while j<5:
    j+=1
  
    if j==3:
        continue

    print(j)
    

    #forloops

    fruits=["apple","banana","cherry"]
    for x in fruits:
       
        if x=="banana":
            continue
    
        print(x)


    veg=["carrot","radish","beetroot"]
    for y in veg:
        print(y)
        if y=='r':
            break


    for x in fruits:
        for y in veg:
            print(x, y)


    for i in range(10):
        print(i)
        i+=1

    