# Create a Simple Car Class
# Create a Car class with attributes like make, model, and year.
# Add a method that returns a description of the car.   

class Cars:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def my_cars(self):
        print(f"My car is {self.make}, {self.model} made in the year {self.year}")

car1 = Cars("Mecedies Benz", "GLK", 2014)
car1.my_cars()
        

# Bank Account
# Design a BankAccount class with attributes for account_number and balance. 
# Include methods to deposit(), withdraw(), and check_balance().

class BankAccount:
    def __init__(self, name, account_number, balance):
        self.name = name
        self._account_number = account_number
        self.__balance = balance
    
    def deposit(self, amount):
        if amount <=0:
            print("Invalid transaction")
            return False
        self.__balance += amount
        print(f"Deposited ${amount}, New Balance is ${self.__balance}")
        print("successful transaction")

    def withdrawal(self, amount):
        if amount > self.__balance:
            print(f" Insufficient Fund!")
            return False
        self.__balance -= amount
        print(f"""
Withdrawal of {amount} was successful
New balance: {self.__balance}
              """)
        
# account_balance = BankAccount("Chibuzo", 1501088427, 5000)
# account_balance.deposit(7000)
# account_balance.withdrawal(10000)

# Student Record
# Create a Student class with properties like name, age, and grade. 
# Add a method to display the student's information.
 
class StudentsProfile:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def my_age(self):
        try:
            my_age = int(self.age)
            print(self.name, my_age, self.grade)
        except ValueError as e:
            print(f"""
{self.name} 
{e}
{self.grade}
""")


    # def display_info(self):
    #     print(f"My name is {self.name}")
    #     # print(f"I am {self.age}yrs old")
    #     print(f"i am a grade {self.grade} student")
        
# student = StudentsProfile("Happiness", "Api", "A")
# student.my_age()


# Rectangle Calculator
# Build a Rectangle class with length and width attributes.
# Include methods to calculate area() and perimeter()

class RectangleCalc:
    def __init__(self, lenght, width):
        self.lenght = lenght
        self.width = width

    def calculator(self):
        print(self.lenght * self.width)


# rectangle1 = RectangleCalc(8, 6)
# rectangle1.calculator()


# Book Library
# Create a Book class with attributes like title, author, and pages.
# Add a method that returns whether the book is a "long read" (over 300 pages)

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def long_read(self):
        if self.pages > 300:
            print(f"""
The book {self.title}, by {self.author}, is a long read book
with pages {self.pages}
""")
        else:
            print(f"{self.title}, {self.author}, {self.pages}")

# book1 = Book("Things fall apart", "Chinua Achebe", 250)
# book1.long_read()

# Simple Calculator
# Design a Calculator class with methods for basic operations: add(), subtract(), 
# multiply(), and divide()

class Calc:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    def sum(self):
        add = self.a + self.b
        print(f"Sum = {add}")
        return add
    
    def minus(self):
        subtract = self.a - self.b
        print(f"Minus = {subtract}")
        return subtract
    
    def times(self):
        multiply = self.a * self.b
        print(f"{self.a} x {self.b} = {multiply}")
        return multiply
    
    def nominator(self):
        divid = round((self.a / self.b), 2)
        print(f"{self.a}/{self.b} = {divid}")  


# arithmetics = Calc(5, 6)
# arithmetics.sum()
# arithmetics.minus()
# arithmetics.times()
# arithmetics.nominator()
        
# Pet Class
# Create a Pet class with attributes name, species, and age. 
# Add a method called speak() that returns different sounds based on the species.

class Pets:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age
    def speak(self):
        if self.species == "dog":
            print("woof "*3)
        elif self.species == "cat":
            print("meow "*3)
        elif self.species == "bird":
            print("tweet "*3)
        else:
            print("Unknown sound")

# animal = Pets("Wisky", "dog", 2)
# animal2 = Pets("Miran", "cat", 1)
# animal3 = Pets("Jane", "bird", 4)
# animal.speak()  
# animal2.speak()
# animal3.speak()     


# Temperature Converter
# Build a Temperature class that stores a temperature value 
# and has methods to convert between Celsius, Fahrenheit, and Kelvin

class Temperature:
    def __init__(self, value, unit):
        self.value = value 
        self.unit = unit

    def celsius_converter(self):
        if self.unit.lower() == "c":
            print(f"{self.value} degree celsius")
        elif self.unit.lower() == 'f':
            c = round((self.value - 32) * 5/9, 0)
            print(f"Temperature = {c} degree celsius")
            return c
        elif self.unit.lower() == 'k':
            if self.value > 273.15:
                c = round(self.value - 273.15, 0)
                print(f"Temperature = {c} degree celsius")
            else:
                print("Invalid Calc.")
            return
        else:
            print (ValueError)
            return False
    def fehrenheit_converter(self):
        if self.unit.lower() == "f":
            print(f"{self.value}{self.unit}")
        elif self.unit.lower() == 'c':
            feh = round((self.value * 9/5) + 32, 0)
            print(f"Temperature = {feh} degree fehrenhiet")
            return feh
        elif self.unit.lower() == 'k':
            feh = round((self.value - 273.15) * 9/5 + 32, 0)
            print(f"Temperature = {feh} degree fehrenhiet")
            return feh
        else:
            print (ValueError)
            return False
    def kelvin_converter(self):
        if self.unit.lower() == "k":
            print(f"{self.value}{self.unit}")
        elif self.unit.lower() == 'f':
            k = round((self.value - 32) * 5/9 + 273.15, 0)
            print(f"Temperature = {k} degree Kelvin")
            return k
        elif self.unit.lower() == 'c':
            k = round(self.value + 273.15, 0)
            print(f"Temperature = {k} degree Kelvin")
            return k
        
        else:
            print (ValueError)
            return False
        
temper = Temperature(20, 'c')
temper1 = Temperature(70, 'f')
temper2 = Temperature(500, 'k')

temper3 = Temperature(15, 'f')
temper4 = Temperature(75, 'C')
temper5 = Temperature(300, 'k')

temper6 = Temperature(215, "k")
temper7 = Temperature(30, 'c')
temper8 = Temperature(599, 'f')

temper.celsius_converter()
temper1.celsius_converter()
temper2.celsius_converter()

temper3.fehrenheit_converter()
temper4.fehrenheit_converter()
temper5.fehrenheit_converter()

temper6.kelvin_converter()
temper7.kelvin_converter()
temper8.kelvin_converter()





# Person Class with Constructor
# Design a Person class with a constructor that takes name and age. 
# Add a method introduce() that prints a greeting with the person's information


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello!, My name is {self.name} and i'm {self.age} years old")
        return True
    

person1 = Person("Happiness", 28)
person2 = Person("Chiamaka", 26)
person3 = Person("Chidobe", 35)


# person1.introduce()
# person2.introduce()
# person3.introduce()
        
# Circle Properties
# Create a Circle class with a radius attribute. 
# Include methods to calculate area() and circumference()

class Circle:
    
    def __init__(self, radius):
        self.radius = radius
        
    def area_circle(self):
        area = round(9.8 * (self.radius**2), 2)
        print (f"Area of a circle = {area}")
        return True
    
    def circumference(self):
        circum_calc = round(2 * 9.8 * self.radius, 2)
        print(f"The Circumference = {circum_calc}")
        return True

# value = Circle(7)

# value.area_circle()
# value.circumference()


