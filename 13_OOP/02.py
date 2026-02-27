class Car:
    brand="" # class variable 
    modl="s"
    # when any function of class is called the first variabl is passed is the object it self like our case when car('toyota','corolla') python make it  car(my_car,'toyota','corolla')
    # make this or self aparamter as first paramter!
    def __init__(this,b,m):
        c=10 # loacl variable of __init__
        this.brand=b # this means  brand as key and b as value will be added to __dict__ of this context object 
        this.model=m # instace variable that added to object itself 
        Car.brand=b # this is class variable 
        
    # functions in class are belongs to class means they are placed in the __dict__ of class itself
    def fullName(self):
        return f"{self.brand},{self.model}"

# this inheritance you can call the super().__init__ first or anywhere depending on need
class ElectricCar(Car):
    def __init__(self,brand,model, batttery_size):
        super().__init__(brand,model) # in this it is = to super(class=electiccar,self)
        print(super())
        self.batttery_size=batttery_size
    
    def display(self):
        print(self.fullName(),",",self.batttery_size,sep="")

def hacked():
    return "hacked"

tesla=ElectricCar("Tesls","Model s","80kn/h")

print(ElectricCar.__mro__)
tesla.fullName=hacked
tesla.display()

print(tesla.__dict__,end='\n\n\n')

print(ElectricCar.__dict__)












# there are no access modifier
# ChatGPT said:

# Exactly 👍 In Python there are no true access modifiers like in Java (public, private, protected) or C++.

# But Python follows a principle called “we are all consenting adults here” → meaning it doesn’t try to stop you from accessing anything, it only gives conventions and name mangling to signal intent.

# 1. Public (default)

# Everything is public by default:

# class Car:
#     def __init__(self):
#         self.brand = "Toyota"   # public


# You can freely access it:

# c = Car()
# print(c.brand)  # Toyota

# 2. Protected (convention with _)

# A single underscore _var means “internal use” — you shouldn’t touch it outside the class, but Python won’t stop you:

# class Car:
#     def __init__(self):
#         self._engine = "V8"   # protected by convention

# c = Car()
# print(c._engine)  # Works, but not recommended

# 3. Private (name mangling with __)

# Double underscore __var triggers name mangling → Python changes the attribute name internally to _ClassName__var.
# This makes it harder (but not impossible) to access:

# class Car:
#     def __init__(self):
#         self.__secret_code = 12345   # private

# c = Car()
# # print(c.__secret_code)  # ❌ AttributeError
# print(c._Car__secret_code)  # ✅ 12345 (mangled name)


# So it’s not true private, just a mechanism to avoid accidental overrides in subclasses.

# 4. Methods follow the same rules
# class Car:
#     def drive(self):       # public
#         pass
    
#     def _diagnose(self):   # protected (convention)
#         pass
    
#     def __reset(self):     # private (mangled)
#         pass

# ✅ Summary

# No real enforcement → just conventions + name mangling.

# var → public.

# _var → protected by convention.

# __var → private (name-mangled).





# -----------------------------------------------------------------------------------------------------

# 🔹 What is MRO?

# MRO (Method Resolution Order) = the order in which Python looks through classes to find an attribute or method.

# Whenever you access something like:

# obj.method()


# Python doesn’t just check the class of obj. It follows the MRO chain — a linear ordering of classes — until it finds the attribute.

# 🔹 Example 1: Simple inheritance
# class A: pass
# class B(A): pass

# print(B.__mro__)


# Output:

# (<class '__main__.B'>, <class '__main__.A'>, <class 'object'>)


# 👉 The order is:

# B

# then its parent A

# then Python’s root object.

# 🔹 Example 2: Multiple inheritance
# class A:
#     def hello(self): print("A")

# class B(A):
#     def hello(self): print("B")

# class C(A):
#     def hello(self): print("C")

# class D(B, C):  # Multiple inheritance
#     pass

# print(D.__mro__)


# Output:

# (<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>)


# 👉 Order is D → B → C → A → object
# This is called C3 linearization (Python’s algorithm to build the MRO).

# So when you do:

# D().hello()


# It prints:

# B


# because MRO finds hello in B first.

# 🔹 Why is MRO important for super()?

# super() uses the MRO to decide which class to call next.
# So inside D, if you do super().hello(), it won’t jump straight to A — it will follow the MRO: after D, comes B, so it calls B.hello.

# This ensures cooperative multiple inheritance works.

# 🔹 Your Example
# print(ElectricCar.__mro__)


# Gives:

# (<class '__main__.ElectricCar'>, <class '__main__.Car'>, <class 'object'>)


# So lookup order:

# ElectricCar

# Car

# object

# That’s why super() in ElectricCar goes to Car.

# ✅ Summary:

# MRO = the linear order Python searches for attributes/methods.

# Stored in Class.__mro__.

# Decides how super() works.

# Python uses C3 linearization to handle multiple inheritance safely.

# ⚡Want me to give you a step-by-step visual trace of how MRO works with a diamond inheritance (the classic “deadly diamond” problem)?











# ---------------------------------------------------------------------------------------------------------------------------------------------------

# Actually, it did call the __init__ of ElectricCar ✅ — but inside that, you explicitly called the parent (Car.__init__) using super().__init__.

# Let’s walk through your code step by step:

# Your Classes
# class Car:
#     def __init__(this, b, m):
#         this.brand = b
#         this.model = m
#         Car.brand = b  # modifies the class variable too

# class ElectricCar(Car):
#     def __init__(self, brand, model):
#         super().__init__(brand, model)  # calls Car.__init__
#         print(super())  # prints the proxy object

# What happens when you run:
# tesla = ElectricCar("Tesls", "Model s")


# Python looks up ElectricCar.__init__
# Since you defined it, that’s the one it calls.

# Inside ElectricCar.__init__, the first line is:

# super().__init__(brand, model)


# super() builds a proxy (<super: <class 'ElectricCar'>, <ElectricCar object>>)

# This proxy finds the next class in the MRO after ElectricCar, which is Car.

# So it calls Car.__init__(self, brand, model).

# Car.__init__ runs, setting:

# self.brand = "Tesls"
# self.model = "Model s"
# Car.brand = "Tesls"   # modifies the class variable


# Back in ElectricCar.__init__, the print(super()) line prints:

# <super: <class 'ElectricCar'>, <ElectricCar object>>

# Why you might think ElectricCar.__init__ didn’t run

# Because both constructors (Car.__init__ and ElectricCar.__init__) look almost the same — they both take (brand, model).
# But the actual flow is:

# First ElectricCar.__init__ is called (since that’s what you constructed).

# Then inside it, you told Python to also run the parent’s __init__.

























# ------------------------------------------------------------------------------------------------------------------- 

# How super() actually works

# super(cls, obj) means:

# “Give me the next class in the MRO after cls, and bind it to obj.”

# So in your case:

# super().__init__(brand, model)


# is shorthand for:

# super(ElectricCar, self).__init__(brand, model)


# Now let’s check the MRO of ElectricCar:

# (<class '__main__.ElectricCar'>, <class '__main__.Car'>, <class 'object'>)


# 👉 Since you’re in ElectricCar, super(ElectricCar, self) means:
# “start searching after ElectricCar in this list”.
# So the next one is Car.

# That’s why it calls Car.__init__.
# It does not restart from the beginning — it continues from the next entry in the MRO.

# 🔹 Why doesn’t it loop back to ElectricCar?

# Because that would create an infinite loop in multiple inheritance.

# Imagine this:

# class A: ...
# class B(A): ...
# class C(A): ...
# class D(B, C): ...


# MRO of D is:

# (D, B, C, A, object)


# If super() restarted from the top every time, you’d get:
# D → B → D → B → D → ... forever.

# Instead, Python’s C3 linearization ensures that super() walks forward through the MRO exactly once, with no backtracking.