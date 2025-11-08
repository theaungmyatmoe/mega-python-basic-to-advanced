class Human:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello ", self.name)

class Student(Human):
    def __init__(self, name):
        super().__init__(name)

    def greet(self):
        super().greet() # when we like to reuse originial function
        print("Hello my friend", self.name)


student = Student("Aung Myat Moe")
student.greet()


