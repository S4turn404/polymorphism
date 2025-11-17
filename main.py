class Car:
   def mileage(self):
      pass
   def kitchen(self):
      pass
   
class BMW(Car):
   def mileage(self):
      print("30 miles per gallon")
   def max_speed(self):
      print("200 mph.")


a = BMW()
a.mileage()
a.max_speed()