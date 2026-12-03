# import necessary pakages 
from abc import ABC, abstractmethod

# create base class
class Animal(ABC):

    # abstract method
    def move (self):
        pass

    #subclasses
class Human(Animal):
    def move(self):
        print("I can walk and run")

class Snake(Animal):
    def move(self):
        print("I can crawl")

class Dog(Animal):
    def move(self):
        print("I can bark")

# Driver code
R = Human()
R.move()
S = Snake()
S.move()
D = Dog()
D.move()
    