class Animals:
    def bark(self):
        print("animalsa are barking")

class Dog(Animals):
    def bark(self):
        print("Dog is Barking")

class Cat(Animals):
    def bark(self):
        print("Cat is mewoing")

def barkingAnimals(animal):
    animal.bark()

l1=[Dog(), Cat()]
for a in l1:
    barkingAnimals(a)
print(Dog.__dict__)