from abc import ABC,abstractmethod
class shapes(ABC):
    @abstractmethod
    def area():
        pass
    @abstractmethod
    def perimeter():
        pass

class Square(shapes):
    def __init__(self,side):
        self.side = side

    def perimeter(self):
        print(4*self.side)

    def area(self):
        print(self.side*self.side)


class circle(shapes):
    def __init__(self,radius):
        self.radius = radius

    def area():
        pass

    def perimeter():
        pass


obj = Square(10)
obj.area()
obj.perimeter()
# dunder method(Magic Methods)
# class Robots:
#     a = 12
#     def __init__(self,name):
#         self.name = name
    
#     def __str__(self):    #dunder method
#         return f"hello my name is {self.name}"
    

# obj = Robots("Alpha1")
# obj2 = Robots("Beta1")

# print(obj)
# print(obj2)

#Add Dunder Method  
# class Numbers:
#     def __init__(self,value):
#         self.value = value

#     def __add__(self, other):   #dunder methods
#         return self.value+ other.value

# a =  Numbers(20)
# b = Numbers(30)
# print(a+b)

# Equal dunder method

# class Numbers:
#     def __init__(self,value):
#         self.value = value

#     def __eq__(self,value):      # dunder method
#         return self.value == value.value
    
# a = Numbers(20)
# b = Numbers(30)
# print(a==b)
# print(dir(list))
