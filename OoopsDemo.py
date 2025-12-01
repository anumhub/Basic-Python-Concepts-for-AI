# classes are user defined blueprint or prototype
# sum, multiplication, substraction, addition
# class have methods, class variables, instance variables, constructor etc
#self keyword is mandatory for calling variable names into method
# instance and class variables have whole diffrent purpose
# constructor name should be __init__
# new keyword is not required when you create object


class Calculator:
    num=100 #  class variable

    def __init__(self,a,b): # constructor
        self.firstNumber=a  # instance variable
        self.secondNumber=b
        print("I am called automatically when object is created")

    def getData(self):  # class method
        print("I am executing as method in class")

    def add(self):
        return self.firstNumber + self.secondNumber + Calculator.num # or self.num

# creating an object of class
# constructor is called when we create object for class , if not created , default constructor is
# created at run time
obj = Calculator(2,3) # parameterized constructor 
obj.getData()
print(obj.num)
print(obj.add())

obj1 = Calculator(4,5)
obj1.getData()
print(obj1.num)
print(obj1.add())
