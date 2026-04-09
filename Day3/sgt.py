import json

students={}

#add student
def add():
    name=input("Enter student name : ")
    marks=list(map(int,input("enter marks :").split()))
    students[name]=marks

def save_data():
    with open("students.json","w") as f:
        json.dump(students,f,indent=4)

def load_data():
  try:
    with open("students.json","r") as f:
        data=json.load(f)
        for name,marks in data.items():
            print(f"{name}:{marks}")
  except:
    students={}

#cal avg
def cal_avg():
    name=input("Enter Student Name : ")
    if name in students:
        avg=sum(students[name])/len(students[name])
        print(f" Average marks of {name} is {avg}")
    else:
        print(f"Sorry, No Student Found with this name {name}")

#view data
def view_data():
    for name,marks in students.items():
        print(f"name :{name},marks :{marks}")

#see topper
def topper():
    if students:
        topper_name=max(students,key=lambda x:sum(students[x])/len(students[x]))
        print(f"Topperis {topper_name} with Average marks {sum(students[topper_name])/len(students[topper_name])}")
    else:
        print("***Sorry, No Student Found***")

#main 
def main():
    load_data()
    
    while True:
        print("1. -------Add Student-----")
        print("2. -------View Data-------")
        print("3. ---Calculate Average---")
        print("4. ---------Topper--------")
        print("5. ----------Exit---------")

        choice=input("Enter your choice: ")

        if choice=="1":
            add()
        elif choice=="2":
            view_data()
        elif choice=="3":
            cal_avg()
        elif choice=="4":
            topper()
        elif choice=="5":
            save_data()
            break
        else:
            print("Invalid choice")
            print("Enter 1 to try again...")
            print("Enter 2 for exit...")
            num=input()
            if num=="1":
                continue
            else:
                break

main()


class student:
    student={}
    def __init__(self,name,id,branch,year):
        self.name=name
        self.id=id
        self.branch=branch
        self.year=year

    def __str__(self):
        return f"Name: {self.name}, ID: {self.id}, Branch: {self.branch}, Year: {self.year}"
    
    #save data
    def save_data(self):
        with open("student.json","w") as file:
            json.dump(student,file,indent=4)

    #view data
    def view_data(self):

        try:
            with open("student.json","r") as f:
                data=json.load(f)
                for student in data:
                    print(student)
        except FileNotFoundError:
            print("No data found.")

    def add_std(self,name,id,branch,year):
        self.name=name
        self.id=id
        self.branch=branch
        self.year=year

    def view_with_id(self,id):
        if id in self.student:
            print(self.student[id])
        else:
            print("Student not found.")

    def main(self):
        while True:
            print("1. Add Student")
            print("2. View Student")
            print("3. View Student by ID")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                name = input("Enter name: ")
                id = input("Enter ID: ")
                branch = input("Enter branch: ")
                year = input("Enter year: ")
                self.add_std(name, id, branch, year)
            elif choice == "2":
                self.view_data()
            elif choice == "3":
                id = input("Enter ID: ")
                self.view_with_id(id)
            elif choice == "4":
                break
            else:
                print("Invalid choice")