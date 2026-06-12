#Types of Inheritance
# Single inheritance
# Multiple Inheritance
# Multilevel Inheritance
# HierarchicalInheritance
# Hybrid Inheritance

#Single Inheritance
# class Parent:
#     def __init__(self):
#         print("This is Parent class constructor")
#     def greet(self):
#       print("This is Parent Class")

# class Child(Parent):
#     def __init__(self):
#         print("This is Child Class Constructor")
#     def show(self):
#         print("This is Child Class")

# obj = Child()
# obj.greet()
# obj.show()

# class Factory:
#     def __init__(self,name,color):
#         self.name = name
#         self.color = color
#     def show(self):
#         print(f"Bag has{self.name} and {self.color} color")

# class Bata(Factory):
#     def __init__(self,name,color,zip,pockets):
#         super().__init__(name,color)
#         self.zip = zip
#         self.pockets = pockets

#     def display(self):
#         print(f"Bag has {self.name},{self.color} color,{self.zip} zip and {self.pockets} pockets")


# Rahul = Bata("Rahul","Purple",4,10)
# Rahul.display()

 #2 Multiple Inheritance
# class Father:   #Parent 1
#      def __init__(self):
#          print("This is Father Class Constructor")
#      def greet_father(self):
#         print("This is Father Class")

# class Mother: # parent2
#     def __init__(self):
#         print('This is Mother class constructor')

#     def greet_mother(self):
#         print("This is Mother Class")


# class Child (Mother,Father): # child 
#     #If  we have to run constructor of father class first
#     def __init__(self):
#         Father.__init__(self)   # sabse pehle father class ka constructor will be run 
#         Mother.__init__(self)    # after father class ,mother class constructor will be run
#     def greet_child(self):
#         print("This is child class")
# obj = Child()
# obj.greet_father()
# obj.greet_mother()
# obj.greet_child()

# class Father:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def greet_Father(self):
#         print(f"Father name is {self.name} and age is {self.age}")
    
# class mother:
#     def __init__(self,favfood,hobby):
#         self.favfood = favfood
#         self.hobby = hobby

#     def greet_mother(self):
#         print(f"Favouritee food of Mother is {self.favfood} and her hobby is {self.hobby}")

# class child(Father,mother):
#     def __init__(self,name,age,favfood,hobby,movie,game):
#         Father.__init__(self,name,age)
#         mother.__init__(self,favfood,hobby)
#         self.movie = movie
#         self.game = game

#     def greet_child(self):
#         print(f"Favourite movie of child is{self.movie} and likes to play {self.game}")

# obj = child("Ravi",45,"Panner Kulche","Cooking","Leo","Cricket")
# obj.greet_Father()
# obj.greet_mother()
# obj.greet_child()