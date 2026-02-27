class myDecripter:
    def __init__(self, fget,fset):
        print("making decripter")
        self.fget=fget
        self.fset=fset
    
    
    def __get__(self,instance ,Class):
        print("in getter")
        if instance==None:
            return self
        return self.fget(instance) # now i have passed the instance as first argument and it will passed as self in particular class 
    
    def __set__(self,instance ,value):
        print("in setter")
        if instance==None:
            return self
        return self.fset(instance,value) # now i have passed the instance as first argument and it will passed as self in particular class 


class myClass:
    def __init__(self,brand,model):
        self.brand=brand
        self._model=model
    
    def getmodel(self):
        return self._model

    def setmodel(self,value):
        self._model=value
    
    model=myDecripter(getmodel,setmodel)


a= myClass("toyota","supra")
print(a)
print(a.model)
a.model="cororlla"
print(a.model)





# Improved version

# Here’s a more precise version of your explanation:

# Descriptor: A class that defines at least one of __get__, __set__, or __delete__.

# Data descriptors implement __set__ or __delete__ (overrides instance __dict__).

# Non-data descriptors implement only __get__.

# Descriptors must be assigned at the class level for Python to invoke their protocol.

# The descriptor methods have special parameters:

# __get__(self, instance, owner)

# __set__(self, instance, value)

# __delete__(self, instance)

# Property decorator (@property): A built-in data descriptor that wraps a getter (and optionally setter/deleter) method, allowing it to be accessed like an attribute while controlling read, write, or delete behavior.

# Stores the functions in a property object at the class level.

# When obj.attr is accessed, Python calls property.__get__ / __set__ / __delete__ under the hood.