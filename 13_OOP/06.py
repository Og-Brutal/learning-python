class Car:
    def __init__(this,b,m):
        this.brand=b # this means  brand as key and b as value will be added to __dict__ of this context object 
        this._model=m # instace variable that added to object itself 
    
    # functions in class are belongs to class means they are placed in the __dict__ of class itself
    def fullName(self):
        return f"{self.brand},{self.model}"
        # when we wrote this a object of property class make and it assign to model key in clas.__dict__ now you can access it like key not function property class demand for property(fget,fset,fdoc)
    @property
    def model(self):
        return self._model
    # when we write this now the name of setter and getter should be same so that we the model.setter function is called the the new object returned with fget,fset should assign to same omodel object
    # under the hood this happen funname(model)=model.setter(model) it return new property object with fget and fset
    @model.setter
    def model(self,model):
        self._model=model
        


my_car=Car("Toyota","Corolla")
# when we acces  it under the hood class.__dict__["model"].fget(self) this is the fget function upon which you write the proertu
print(my_car.model)
# when we write this car.__dict__["model"].fset(self,value) this set the value
my_car.model="civic"
print(my_car.model)




# but it is not fetvhing from @model.seter
# ChatGPT said:

# Exactly — and that’s the subtle part most people miss.

# When you write:

# @model.setter
# def model(self, value):
#     self._model = value


# The @model.setter doesn’t fetch the function name from the decorator.
# Instead, here’s what happens under the hood:

# 🔎 Step by step

# Class body is being executed
# Python executes everything inside the class top to bottom, building up a temporary dictionary (class.__dict__) that will become the class.

# Getter defined

# @property
# def model(self): ...


# → Creates a property object with only fget.
# → Stores it in the class dict:

# Car.__dict__["model"] = <property fget=model>


# Setter defined

# @model.setter
# def model(self, value): ...


# Here, model (in @model.setter) refers to the property object from step 2.

# The decorator calls property.setter(self, func).
# That returns a new property object that has both fget and fset.

# Now Python assigns that new property object into the class dictionary under the function’s name ("model").
# So it replaces the old one:

# Car.__dict__["model"] = <property fget=model, fset=model>


# Result
# At the end, the class has just one key "model", mapped to a property object with both getter and setter.

# ❌ If names don’t match

# If instead you did:

# @model.setter
# def set_model(self, value): ...


# Then Python would do:

# Car.__dict__["set_model"] = <property fget=model, fset=set_model>


# So now:

# Car.model → still only getter (no setter)

# Car.set_model → a different property object nobody uses

# That’s why obj.model = ... fails.

# ✅ Answering your doubt directly:
# The setter is not fetched “from @model.setter” — the decorator just produces a new property object. The function name (model) is what decides the dict key under which that property is stored. That’s why the names must match.

# Do you want me to rewrite your example in the manual equivalent form (using property(getter, setter)) so you can see clearly how Python wires them together?




















# when we write @property what is going under the hood and when i do obj.property= then what the under hood done
# ChatGPT said:

# Great question 👌 Let’s go under the hood of @property step by step.

# 1. What happens when you write @property?

# When you decorate a method with @property, Python takes that function and wraps it into a special built-in class called property (a descriptor).

# Example:

# class Car:
#     @property
#     def model(self):
#         return "Corolla"


# is actually the same as writing:

# class Car:
#     def get_model(self):
#         return "Corolla"

#     model = property(get_model)   # replace method with property object


# So in the class dictionary (Car.__dict__), model is no longer a function — it’s a property object.

# 2. How does obj.model work?

# When you access obj.model, Python sees that model is a descriptor (property is one).
# It calls:

# Car.__dict__["model"].__get__(obj, Car)


# If a getter was defined (@property), it runs your method.

# That’s why you don’t call obj.model() — you just access it like an attribute.

# 3. What happens with obj.model = "Supra"?

# Assignment triggers the descriptor’s __set__ method:

# Car.__dict__["model"].__set__(obj, "Supra")


# If you defined a setter with @model.setter, that method runs.

# If you didn’t, Python raises:

# AttributeError: can't set attribute

# 4. What about del obj.model?

# That calls:

# Car.__dict__["model"].__delete__(obj)


# If you defined a deleter with @model.deleter, it runs.

# Otherwise you get an AttributeError.

# 5. Big picture

# @property = creates a property object (descriptor) with only a getter.

# @<name>.setter = adds a setter to that same property object.

# @<name>.deleter = adds a deleter.

# So really, you’re teaching Python what to do when get/set/delete is used on that attribute.

# Example (with debug prints)
# class Car:
#     def __init__(self, model):
#         self._model = model

#     @property
#     def model(self):
#         print("GETTER CALLED")
#         return self._model

#     @model.setter
#     def model(self, value):
#         print("SETTER CALLED")
#         self._model = value

#     @model.deleter
#     def model(self):
#         print("DELETER CALLED")
#         del self._model


# c = Car("Corolla")
# print(c.model)     # GETTER CALLED → Corolla
# c.model = "Supra"  # SETTER CALLED
# del c.model        # DELETER CALLED


# ✅ So:

# obj.property → calls __get__.

# obj.property = value → calls __set__.

# del obj.property → calls __delete__.

# Would you like me to draw the exact flow in memory (with __dict__ lookups and descriptor calls) so you can see how Python decides between instance variables and property methods?

# You said:
# class Car:
#     def get_model(self):
#         return "Corolla"

#     model = property(get_model)  

# what is under the hood of this
# ChatGPT said:

# Perfect 👌 You just wrote the manual equivalent of @property. Let’s peel it layer by layer.

# 1. What you wrote
# class Car:
#     def get_model(self):
#         return "Corolla"

#     model = property(get_model)


# When the class is created:

# Python sees model = property(get_model).

# It calls the built-in property class constructor:

# property(fget=get_model, fset=None, fdel=None, doc=None)


# That creates a property object that knows:

# fget = get_model (getter function)

# fset = None (no setter)

# fdel = None (no deleter)

# So in Car.__dict__, the key "model" points to a property descriptor object, not a function.

# 2. What happens on c.model
# c = Car()
# print(c.model)


# Python does this under the hood:

# It looks in c.__dict__ → doesn’t find "model".

# It looks in Car.__dict__ → finds "model", which is a property object.

# Since property implements __get__, Python calls:

# Car.__dict__['model'].__get__(c, Car)


# Which internally calls your get_model(self) → "Corolla".

# 3. What happens on c.model = "Supra"

# Assignment goes like this:

# Car.__dict__['model'].__set__(c, "Supra")


# But you never provided a setter (fset=None), so property.__set__ raises:

# AttributeError: can't set attribute

# 4. What happens on del c.model

# Same story:

# Car.__dict__['model'].__delete__(c)


# Since fdel=None, you get:

# AttributeError: can't delete attribute

# 5. Big picture

# property(get, set, del) builds a descriptor.

# Attribute access (obj.model) is intercepted by descriptor methods (__get__, __set__, __delete__).

# If you only pass get_model, it’s read-only.

# ✅ So your code is exactly what @property does under the hood:

# class Car:
#     @property
#     def model(self):
#         return "Corolla"


# is just syntactic sugar for the property(get_model) version.

# Do you want me to open up the actual source code of property in CPython so you can see its __get__, __set__, and __delete__ methods?