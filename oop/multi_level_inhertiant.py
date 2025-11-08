class GrandParent():
    def greet_grand_parent(self):
        print("Hello grand parent")

class Parent(GrandParent):
    def greet_parent(self):
        print("Hello parent")

class Child(Parent):
    def greet(self):
        print("Hello child")

child = Child()
child.greet()
child.greet_parent()
child.greet_grand_parent()