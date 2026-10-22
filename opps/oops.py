# class Student:
#     def __init__(self,name,age): #Constractar
#         self.name  = name
#         self.age = age
#     def introduce(self):
#         print(f"my name is {self.name} and i am {self.age} year old.")
# student1 = Student("Maxi",22)
# student2 = Student("shy",21)

# student1.introduce()
# student2.introduce()


















# class Student:
#     def __init__(self,name,age):
#         Student.name = name
#         Student.age = age
#     def intoduction(self):
#         print(f"Student Name is {Student.name} and student Age {Student.age}")

# student1 = Student("Maxi",22)

# student1.intoduction()





# class Employee:
#     def __init__(self,name,salary,designation):
#         self.name = name
#         self.salary = salary
#         self.designation = designation
#     def display_details(self):
#         print(f"Name : {self.name} salayer : {self.salary} designation{ self.designation}")

# employee1 = Employee("Maxi",200000,"a leader's designation of his own successor")
# employee1.display_details()


class Bankccount:
    def __init__(self,account_holder,balance):
        self.name = account_holder
        self.balance = balance
    def deposite(self,amount):
         self.balance += amount
         print(f"here is the total amount {self.balance}")
account_holder1 = Bankccount("maxi",5000)
account_holder1.deposite(500)


