class Cat:
    def speak(self):
        print("meow")

class Dog(Cat):
    def speak(self):
        super().speak()
        print("bark")


obj=Dog()
obj.speak()

# for obj in [Dog(), Cat()]:
#     obj.speak()