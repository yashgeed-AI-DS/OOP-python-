 #Multilevel Inheritance  # One child class  become parent of another class
# class A:
#     def greet (self):
#         print("This is class A")
# class B(A):
#     def show(self):
#         print("This is class B")

# class C (B):
#     def details(self):
#         print("This is class C")

# obj = C()
# obj.show()
# obj.greet()
# obj.details()

# class CEO:
#     def __init__(self):
#         print("This is CEO class")

# class Manager(CEO):
#     def __init__(self):
#         super().__init__()
#         print("This is Manager class constructor")

# class Employee(Manager):
#     def __init__(self):
#         super().__init__()
#         print("This is Employee class constructor")

# rahul = Employee() 

#Hierarchical = one parent multiple child

# class Parent:
#    def greet(self):
#       print("This is parent class")

# class child1(Parent):
#    pass

# class child2(Parent):
#    pass

# obj = child2()
# obj.greet()
# obj = child1()
# obj.greet()

# class Account:
#    def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance

#    def details(self):
#        print(f"Hello{self.name}you have {self.balance}")

# class saving(Account):
#     def __init__(self,name,balance,gender):
#         super().__init__(name,balance)
#         self.gender = gender
        
#         print(f"This is Saving class constructor : {self.name} , {self.balance} , {self.gender}")

# class Current(Account):
#     def __init__(self,name,balance,type):
#         super().__init__(name,balance)
        
#         self.type = type
#         print(f"This is current class constructor : {self.name} , {self.balance} , {self.type}")
        
# obj = Current("Yash",500000,"Current")
# obj = saving("Yash",10000000,"Male") 