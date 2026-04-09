from abc import ABC, abstractmethod
from secrets import choice
class EMP(ABC):
     
        

    @abstractmethod
    def display_emp(self):
        pass

    @abstractmethod
    def add_salary(self, salary):
        pass
    @abstractmethod
    def status(self):
        pass

class LOGIC(EMP):
   # employees = []
    def add_emp(self,name,id,salary):
     emp={
        "name": name,
        "id": id,
        "salary": salary
    }
     self.employees.append(emp)
    print("Employee added successfully.")
    
    def __init__(self):
       self.employees = []

    def display_emp(self):
        if not self.employees:
            print("No employees found ❌")
        for emp in self.employees:
            print(emp)

    def add_salary(self,id,amount):
        for emp in self.employees:
            if emp["id"] == id:
                emp["salary"] += amount
                print("Salary updated successfully.")
                return
            else:
                print("Employee not found.")

    def status(self,id):
        for emp in self.employees:
            if emp["id"]==id:
                if emp["salary"] > 50000:
                    print("Status: Senior Employee")
                else:
                    print("Status: Junior Employee")
                return
            else:
                print("Employee not found.")    
        
    #save data by json
    
    

obj=LOGIC()



while True:
        print("1. Add Employee")
        print("2. Display Employee")
        print("3. Add Salary")
        print("4. Check Status")
        print("5. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            name = input("Enter name: ")
            id = input("Enter ID: ")
            salary = float(input("Enter salary: "))
            obj.add_emp(name, id, salary)
        elif choice == 2:
            obj.display_emp()
        elif choice == 3:
           id = input("Enter ID to add salary: ")
           salary = float(input("Enter salary to add: "))
           obj.add_salary(id,salary)
        elif choice == 4:
            obj.status()
        elif choice == 5:
            break
        else:
            print("Invalid choice")