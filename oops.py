#1)write a prog python to create a student class that stores the student name,roll num,display both deatils using an object of the class
class Student:
    def __init__(self,name,rollno):
       self.name=name
       self.rollno=rollno
    
    def display(self):
        print('student name:',self.name)
        print('student rollno:',self.rollno)
student1=Student('chinmai',228) 
student1.display()       

#2)write a python prog to create a car class with attributes brand and model.create an object and  display the car ingormation using a method

class car:
    def __init__(self,brand,model):

        self.brand=brand
        self.model=model
    def display(self):
        print(f'the car brand is {self.brand} , and the model is {self.model}')
car1=car('volkswagen','virtus')        
car1.display()

#3)write a python class named book that stores the little and author of abook.use a constructor(_init_)to initialise these details and a method to display them.
 
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    def displaybook(self):
        print(f'{self.author}:is writer of the {self.title}')
book1=Book('Mahabharata','Maharishi Veda Vyasa')            
book1.displaybook()

#4)write a python prog that defines an employee class. store employee name ,salary in the class and display them using an object
class Employee:
    def __init__(self ,employeename,salary):
        self.employeename=employeename
        self.salary=salary
    def display(self):
        print(f'my brother name is{self.employeename} and he salary is{self.salary}')
e1=Employee('kiran','2lakhs')           
e1.display()

#5)write a prog pyhton to create a rectangle class with attributes length and breadth use the and display the area of the rectangle
class rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def display(self):
        print(f'the area of rectangle is {self.length*self.breadth}')
r1=rectangle(14,6)
r1.display()    

#6)write a pytho class laptop with attributes brand and price.display the laptop details using an
#instance method.
class laptop:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def dispaly(self):
        print(f'my laptop brand is{self.brand} and its cost is {self.price}')  
l1=laptop('hp','40k')
l1.display()          

#7) create a class bankaccount that stores account holder name and balance.write a method to 
#display these details.
class bankaccount:
    def __init__(self,holdername,balance):
        self.holdername=holdername
        self.balance=balance
    def details(self):
        print(f'bank account holer name is {self.holdername} and balance is {self.balance}')  
          