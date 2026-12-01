# Class creation 
class MyClass:


      # private attribute
    __private_attr = 27;

    # private method
    def __private_method(self):
        print(" I'm inside class myclass")

        #function to print value of private attribute
    def hello(self):
        print("Private attribute value is:",self.__private_attr)

        # object creation
foo = MyClass()
foo.hello()
foo.__private_method()
