class Students:
    def __init__(self,name,age,email,number):
        self.name = name
        self.age = age
        self.email = email
        self.number = number

    def display(self):
        print(f"Name:{self.name}")
        print(f"Age :{self.age}")
        print(f"email:{self.email}")
        print(f"self.number:{self.number}")


class  Class10Admission(Students):
    def __init__(self,name,age,email,number):
        super().__init__(name,age,email,number)

    print("AdmissioN Succesfull")

class Class12Admission(Students):
    def __init__(self,name,age,email,number):
        super().__init__(name,age,email,number)

        if self.age >=16:
            print("Admission Successfull")

        else:
            print("Admission Failed")

print("Press 1 for class 10 admission")
print("Press 2 for class 12 admission")

choice = int(input("enter your choice:"))
name = input("Tell Your Name:")
age = int(input("Tell Your age:"))
email = input("Tell your email:")
number = input("Tell Your phone number:")


if choice==1:
        Student1 = Class10Admission(name,age,email,number)
        Student1.display()

if choice==2:
    Student1 = Class12Admission(name,age,email,number)
    Student1.display()