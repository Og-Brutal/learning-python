class Car:
    def __init__(self,brand,model):
        self.__brand=brand # by naming our instancce variable __name python not fully private it it only change its name to _clasname__varname (mangled)
        self.model=model
    def get_brand(self):
        return self.__brand



my_car=Car("Toyota",'Corolla')
# print(my_car.__brand)
print(my_car.get_brand())
print(my_car._Car__brand)