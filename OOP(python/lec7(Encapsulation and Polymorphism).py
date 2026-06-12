# class animal:
#     name = "lion"  # public attributes
#     _age = 12       # protected attribute
#     __height =120   #private attribute 
#     def speak(self):           # public object method
#         print("The lion roars")
    
#     def _walk(self):                 # protected object method
#         print("The lion is walking")   

#     def __sleep(self):   #private method
#         print("The lion is sleeping")

# obj = animal()
# print(obj.speak())
# print(obj.__height)
# # obj.__sleep()

# #private attribute and methods cannot be accessed by
# #your objects and inherited classes


#Polymorphism
# class Animal:
#   a = "lion"
#     def speak(self):
#         print("Animals are shouting")

# class Human:
#    a = "Harsh"
#     def speak(self):
#         print("Human are intelligent so they are speaking")

# obj1= Animal()
# obj2 = Human()
# obj1.speak()
# obj2.speak()

#Both the speak methods appears to be
# same but both have different task and this is known as polymorphism


class Reebok:
    def __init__(self,material,size):
        self.material = material
        self.size = size

    def details(self):
        print("Your bag detail is :")
        print(self.material)
        print(self.size)

class Campus(Reebok):
    def __init__(self,material,size,color):
        super().__init__(material,size)
        self.color = color

    def details(self):
        print(self.color)
        print(super().details())

# obj1 = Campus("leather",10,"black")
# obj1.details()
obj1 = Reebok('polyester',5)
obj1.details()

# a child class object has the power to call methods and 
# attributes of a parent class, but he cannot call the details
# method of his parent class cause that details methods
# is overridden and this concept is known as method OVERRIDING

 # OVERLOADING
# method overloading is a concept where you can define 
# similar name methods inside a single class with
# different parameters
# class animal:
#     def hello(self,a):
#         print("How are you")

#     def hello(self,a,b):
#         print("How are you man")