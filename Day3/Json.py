import json

data={"name":"dada","age":22}
json_string=json.dumps(data)
print(json_string)

#loads
json_string='{"name":"pravi","age":22}'
data=json.loads(json_string)
print(data)
print(data["name"])

#save data to file
data={"name":"imran","age":20}
with open("student.json","w") as f:
    json.dump(data,f,indent=4)
    print("Data saved to student.json")

#read data from file
with open("student.json","r") as f:
    data=json.load(f)
    print(data)

#example full json
student={
    "hema":[98,99],
    "pavana":[95,96]
}

#save 
with open("student.json","w") as f:
    json.dump(student,f,indent=4)
    print("Data saved to student.json")

#read
with open("student.json","r") as f:
    data=json.load(f)
    print(data)

for name,marks in data.items():
    avg=sum(marks)/len(marks)
    print(name,"average: ",avg)