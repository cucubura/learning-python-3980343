# LinkedIn Learning Python course by Joe Marini
# Example file for working with classes
#
class Vehicle():
  def __init__(self,bodytype):
    self.bodytype = bodytype


class Car(Vehicle):
  def __init__(self, enginetype, fuel):
    super().__init__("car")
    self.enginetype = enginetype
    self.fuel=fuel
    self.wheels=4
    self.seats=4

car1= Car("ice","petrol")
print(car1.enginetype)
print(car1.bodytype)


    

