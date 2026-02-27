class Car:
    __brand="anyBrand"
    modl="s"
    # when any function of class is called the first variabl is passed is the object it self like our case when car('toyota','corolla') python make it  car(my_car,'toyota','corolla')
    # make this or self aparamter as first paramter!
    def __init__(this,b,m):
        this.brand=b # this means  brand as key and b as value will be added to __dict__ of this context object 
        this.model=m # instace variable that added to object itself 
        
    # functions in class are belongs to class means they are placed in the __dict__ of class itself
    def fullName(self):
        return f"{self.brand},{self.model}"
    @staticmethod    
    def generalDescription():
        print("Car is source of transport",Car.__brand)


my_car=Car('Toyota',"Corolla")
my_car.generalDescription()
Car.generalDescription()
print(Car._Car__brand)