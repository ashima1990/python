# importing necessary modules
from abc import ABC, abstractmethod

# create base class
class Absclass(ABC):

    #Function to print value
    def print(self,x):
        print ("passed value is : ",x)

        #abstract method
    @abstractmethod
    def task (self ):
        print("we are inside abstract method")

#create sub class
class test_class(Absclass):
    def task(self):
        print("we are inside abstract method of sub class")

    #object of test_class created
test_obj = test_class()
test_obj.task()
test_obj.print(100)