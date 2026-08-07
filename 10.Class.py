# Basic syntax
# class Car:
#     brand = None
#     model = None
# my_car = Car()
# print(my_car)

# Creating initializing function.  ---->        To create a new variable which user will give
# class Car:
#     def __init__(self,userBrand, userModel):                                # Helps to access the variable + works same as this. +
#         self.brand = userBrand
#         self.model = userModel
# my_car = Car("Tata","Naeo")
# print(my_car.brand)

# Creating normal function 
# class Car:
#     def __init__(self,userBrand, userModel):                                # Helps to access the variable + works same as this. +
#         self.brand = userBrand
#         self.model = userModel
#     def calling_name(self):
#         return f'{self.brand} {self.model}'
    
# my_car = Car("Tata","Naeo")
# print(my_car.calling_name())

# Inheritance 
# class Car:
#     def __init__(self,userBrand, userModel):                                # Helps to access the variable + works same as this. +
#         self.brand = userBrand
#         self.model = userModel

#     def calling_name(self):
#         return f'{self.brand} {self.model}'
# class Electric(Car):
#     def __init__(self, userBrand,userModel, battery):
#         super().__init__(userBrand,userModel)
#         self.battery = battery


# tesla = Electric("Tesla", "CyberTruck", "Lithium")
# print(tesla)
# print(tesla.brand, tesla.model, tesla.battery)
# print(tesla.calling_name())

# Private Class         --->        Encapcuation
# class Car:
#     def __init__(self,userBrand, userModel):                                # Helps to access the variable + works same as this. +
#         self.__brand = userBrand                                            # __brand only accessabe inside the class not outside of it
#         self.model = userModel

#     def calling_name(self):
#         return f'{self.__brand} {self.model}'

# car = Car("Tesla", "Cyber Truck")
# print(car.__brand)                                              # So this has become un reachable attribute

# Polymorphism
# class Car:
#     def __init__(self,userBrand, userModel):                                # Helps to access the variable + works same as this. +
#         self.brand = userBrand
#         self.model = userModel

#     def calling_name(self):
#         return f'{self.brand} {self.model}'

#     def new_name(self):
#         return "Parent Car"
    
# class Electric(Car):
#     def __init__(self, userBrand,userModel, battery):
#         super().__init__(userBrand,userModel)
#         self.battery = battery
#     def new_name(self):
#         return "Child Electric"

# electricCar = Electric("Tesla","Cyber Truck","Lithium")
# print(electricCar.new_name())
# normalCar = Car("Tata","Nano")
# print(normalCar.new_name())

# Calculate number of Cars
# class Car:
#     count = 0
#     def __init__(self,userBrand, userModel):                                # Helps to access the variable + works same as this. +
#         self.brand = userBrand
#         self.model = userModel
#         Car.count+=1   # or Car.count

#     def calling_name(self):
#         return f'{self.brand} {self.model}'

#     def new_name(self):
#         return "Parent Car"
# car = Car("Tata","nano")
# new_car = Car("Tata","nano2")
# new_new_car = Car("Tata","nano3")
# print(new_new_car.count)
# # or
# print(Car.count)                # Better cause no new object to create 

# Static method:
    # Does not use self or cls.
    # Can't access the inner data of class ---->    caue you can't use Slef
    # It belongs to the class logically but can be called using
    # either the class or an object.
# class Car:
#     @staticmethod
#     def car_description():
#         return "Four wheels"
# my_car = Car()
# print(my_car.car_description())
# print(Car.car_description())

#  Read Only Attribute
# class Car:
#     def __init__(self):
#         self.__ReadOnly = "This can only be read"  # Private attribute
#     @property                       # Only some can access and can ony be call without ()
#     def personal_info_func(self):
#         return self.__ReadOnly
# car = Car()
# # print(car.personal_info_func())  # Can't be accessed with ()
# print(car.personal_info_func)

# Check wether it is instance ?
# class Car:
#     def __init__(self,userBrand, userModel):                                # Helps to access the variable + works same as this. +
#         self.brand = userBrand
#         self.model = userModel

#     def calling_name(self):
#         return f'{self.brand} {self.model}'
# class Electric(Car):
#     def __init__(self, userBrand,userModel, battery):
#         super().__init__(userBrand,userModel)
#         self.battery = battery
# elec_car = Electric("Tesla","CyberTruck","Lithium")
# print(isinstance(elec_car,Car))
# print(isinstance(elec_car,Electric))

# Multiple Inheritance
class Car:
    def __init__(self,userBrand, userModel):                                # Helps to access the variable + works same as this. +
        self.brand = userBrand
        self.model = userModel
class Battery:
    def battery(self):
        return "This is lithium battery"
class Engine:
    def engine(self):
        return "This is Horse enigne"
class MyCar(Battery,Engine,Car):
    def myCar(self):
        return "This is my Car"
car = MyCar("Tata","Nano")
print(car.battery())
