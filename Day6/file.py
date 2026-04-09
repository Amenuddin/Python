
#file handling
import csv
import json
with open ("data.txt","w") as f:
    f.write("dada")

with open("data.txt","r") as f:
    data=f.read()
    print(data)

dada={" ": " "}
with open("dada.json","w") as f:
    json.dump(dada,f,indent=4)

with open("dada.json","r") as f:
    x=json.load(f)
    print(x)

with open("pravi.txt","w") as f:
    f.write("Rich kid")

with open("pravi.txt", "r") as f:
    y=f.read()
    print(y)

with open("imran.csv","w") as f:
    # f.write("ktm boy")
    # f.write("nepal")
    writer=csv.writer(f)
    
    writer.writerow(["ktm boy", "nepal"])

with open("imran.csv","r") as f:
    # z=f.read()
    # print(z)
    z=csv.reader(f)
    for row in z:
        print(row)

a={"name":"dada","age":222}
b={}
with open("a.txt", "w") as f:
    f.write(str(a))
with open("a.txt", "r") as f1, open("b.txt", "w") as f2:
    m=f2.write(f1.read())

with open("b.txt", "r") as f2:
    print(f2.read())