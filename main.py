#Write a program to create a parent class Person (attributes - name, id number) with a method display to display the attributes. 
# Next, create a child class Employee (attributes - name, id number, salary, post). Access the attributes of parent class in child class. 
# Then, create an object for child class and call the display method to display the name and id number.
class Person:
    def __init__(self,name,id_num):
        self.name=name
        self.id_num=id_num
    def display(self):
        print("My name is", self.name)
        print("My id number is", self.id_num)
        print("My salary is", self.salary)
        print("My post is", self.post)
class Employee(Person):
    def __init__(self,salary,post,name,id_num):
        self.salary=salary
        self.post=post
        Person.__init__(self,name,id_num)
Employee_1=Employee(3000,"Lead manager", "Siddhant",1033140)
Employee_1.display()