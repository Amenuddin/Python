import json

class Student:
    def __init__(self):
        self.students = []

    # Add student
    def add_std(self, name, id, branch, year):
        student = {
            "name": name,
            "id": id,
            "branch": branch,
            "year": year
        }
        self.students.append(student)
        self.save_data()
        print("Student added successfully!")

    # Save data
    def save_data(self):
        with open("student.json", "w") as file:
            json.dump(self.students, file, indent=4)

    # View all students
    def view_data(self):
        try:
            with open("student.json", "r") as f:
                data = json.load(f)
                for s in data:
                    print(s)
        except FileNotFoundError:
            print("No data found.")

    # View by ID
    def view_with_id(self, id):
        try:
            with open("student.json", "r") as f:
                data = json.load(f)
                for s in data:
                    if s["id"] == id:
                        print(s)
                        return
                print("Student not found.")
        except FileNotFoundError:
            print("No data found.")

    # Menu
    def main(self):
        while True:
            print("\n1. Add Student")
            print("2. View Students")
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


# Run
s1 = Student()
s1.main()