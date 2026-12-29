
# Python Program to Demonstrate OOP Principles

from abc import ABC, abstractmethod

# 1. Encapsulation
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def display(self):
        print("Student Name:", self.name)
        print("Marks:", self.__marks)


# 2. Inheritance
class CollegeStudent(Student):
    def show_college(self):
        print("College: Nagarjuna College")


# 3. Polymorphism
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")


# 4. Abstraction
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def area(self):
        print("Area of Rectangle:", 10 * 5)


# Main Program
print("OOP PRINCIPLES IN PYTHON")
print("------------------------")

# Encapsulation and Inheritance
s = CollegeStudent("Sanjana", 90)
s.display()
s.show_college()

# Polymorphism
print("\nPolymorphism:")
a = Dog()
a.sound()

# Abstraction
print("\nAbstraction:")
r = Rectangle()
r.area()
