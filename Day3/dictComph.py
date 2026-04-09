#dict comph
d={x:x*x for x in range(5)}
print(d)

e={x:x+1 for x in range(3)}
print(e)

f={x:x*x for x in range(5) if x%2==0}
print(f)

#from list
key=["a","b","c"]
d={k: 0 for k in key}
print(d)

d={"a":1,"b":2}
new_d={v:k for k,v in d.items()}
print(new_d)
