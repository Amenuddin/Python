import json
Students={}

#load data from file
def load_data():
   global students
   try:
       with open("students.json","r") as f:
         students=json.load(f)
   except:
       students={}

#save data
def save_data():
   with open("students.json","w") as f:
      json.dump(Students,f,indent=4)

#add student
def add_std():
   name=input("enter name: ")
   marks=list(map(int,input("enter marks: ").split()))
   students[name]=marks
   print("student added")

#view student
def view_std():
    if not students:
      print("No data avalible")
      return
    for name,marks in students.items():
        print(name," : ",marks)

def cal_avg():
   name=input("enter student name:  ")
   if name in students:
      avg=sum(students[name])/len(students[name])
      print(f"{name}:{avg}")
   else:
      print("student not found")

def find_topper():
   topper=None
   highest= 0
   for name,marks in students.items():
        avg=sum(marks)/len(marks)
        if avg > highest:
           highest = avg
           topper = name

   if topper:
      print(f"topper:{topper}({highest})")
   else:
      print("no data")

def main():
   

   while True:
      print("student grade tracker")
      print("1. Add Student")
      print("2. View Students")
      print("3. Calculate Average")
      print("4. Find Topper")
      print("5. Save & Exit")

      choice=input("enter choice: ")
      if choice=="1":
            add_std()
      elif choice=="2":
            view_std()
      elif choice=="3":
            cal_avg()
      elif choice=="4":
           find_topper()
      elif choice=="5":
           save_data()
           print("Data saved successfully.Exiting...")
           break
      else:
           print("Invalid choice")

           break
      
   
main()
