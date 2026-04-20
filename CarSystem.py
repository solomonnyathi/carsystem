class Car:
    def __init__(self, brand):
        self.brand = brand
        
    def say(self):
        print(self.brand + " car is driving")
        
car1 = Car("Toyota")
car1.say()

