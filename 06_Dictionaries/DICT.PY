#first way to intiliaze a dictionary
my_dict=dict(shampoo="cosmetics",paint="clothing");
print(my_dict);
#second way
my_dict2={"shampoo":"cosmetics","paint":"cloths"}
print(my_dict2)

#------------------------------------------------------#
print(my_dict2.get("shampoo"))
print(my_dict2["paint"])

for item in my_dict2:
    print(item,my_dict2[item]);

for item,itemType in my_dict2.items():
    print(item,itemType);

if "shampoo" in my_dict2:
    print("yes shampoo is present")
    
    

#addition
my_dict2["shrt"]="clothing";
print(my_dict2)


#deletion

my_dict2.pop("shrt");
print(my_dict2)

my_dict2.popitem();

print(my_dict2)
#update
# The .update() method updates a dictionary with key–value pairs from another dictionary (or from an iterable of key-value pairs).
# If a key already exists → its value gets overwritten.
# If a key doesn’t exist → it gets added.
chai_types1={"masala":"nice","ginger":"good","lemon":"love"}
chai_types2={"earl grey":"citrus","karak chai":"teezz patti","ginger":"good2"};
chai_types1.update(chai_types2);

print(chai_types1)



#2d dictionary

students={
    "ali":{"fullname":"ali ahmad","roll_number":"23f3011"},
    "haseeb":{"fullname":"rana haseeb","roll_number":"23f3096"},
    "musa":{"fullname":"musa rehan","roll_number":"23f3093"}
}
print(students)
print(students["ali"]["roll_number"])

for stuName,stuDet in students.items():
    print(stuName,stuDet)

squared_nums={x:x**2 for x in range(6)};
print(squared_nums);
print(type(squared_nums[0]))

#emptying list
squared_nums.clear();
print(squared_nums)

#forming dictionary

keys=["s11","s12","s13"]
values=["wahab","ali","ahmad"]
new_dict=dict.fromkeys((key for key in keys),(value for value in values))
print(new_dict)
print(next(new_dict["s11"]));


oref=(key for key in keys);
print(oref)
print(oref)
print(next(oref))
print(next(oref))
print(next(oref))



# so when we write like [x** for(key in keys)] it is list comprehension because of [] this sign
# when we write (x** for key in keys) its a genrator expression for which the the python make a generator function for this and yield valuesfrom keys
# so when we write this line generator expression it returns the object because the generator function return object due to this line we geta refrence of this object
# now we can access values from this object by next(obj) this call it will yield one by one value when you callit 
# or you can use it as list in loop to traverse because it is iterator loop accept the iterator or iterable.











# Iterable = an object that can return an iterator (e.g. list, dict, str, range).

# Iterator = an object that produces values one at a time with __next__() (e.g. generator, file object).

# A generator object (like oref) is already an iterator.
# Close ⚡ but let’s be precise with Python terminology:

# (key for key in keys)


# is not a generator function — it is a generator expression.

# 🔹 Difference
# 1. Generator Function

# A generator function is made with def + yield:

# def gen_func(keys):
#     for key in keys:
#         yield key

# g = gen_func(["a", "b", "c"])
# print(g)  # <generator object gen_func at ...>


# When you call gen_func(), Python gives you a generator object.
# The body of the function is not executed until you iterate.

# 2. Generator Expression

# A generator expression is a shorthand syntax for the same thing:

# keys = ["a", "b", "c"]
# g = (key for key in keys)
# print(g)  # <generator object <genexpr> at ...>


# Internally, Python actually builds an implicit generator function for you behind the scenes.
# That’s why the result is also a generator object.

# 🔹 How to Think About It

# (key for key in keys) → generator expression (syntactic sugar).

# Equivalent to:

# def _hidden():
#     for key in keys:
#         yield key
# g = _hidden()


# So you’re right that it behaves as if a generator function was created, but in Python docs:

# gen_func with yield = generator function.

# (expr for x in iterable) = generator expression.

# Both produce a generator object when executed.

# ✅ So the correct statement is:
# (key for key in keys) is a generator expression which produces a generator object (like calling a generator function).



print(hasattr(oref, "__iter__"))   # True (it’s iterable)
print(hasattr(oref, "__next__"))   # True (it’s an iterator)
# array unwrapping
# then why we are applying *
# ChatGPT said:

# Excellent "why" question 🤔 — let’s get to the reason we use * in unpacking.

# 🔹 Without *

# Python requires the number of variables on the left to exactly match the number of elements in the iterable.

# keys = ["s1", "s2", "s3"]

# a, b, c = keys   # ✅ works
# a, b = keys      # ❌ ValueError: too many values to unpack


# So if you don’t know the exact length, this becomes a problem.

# 🔹 With *

# The * tells Python:

# “This variable should collect whatever extra values are left over into a list.”

# Example:

# keys = ["s1", "s2", "s3"]

# a, b, *rest = keys
# print(a, b, rest)   # s1 s2 ['s3']


# Why is this useful?

# You don’t care about all values, only some of them.

# You don’t know how many values there are in advance.

# You want flexibility instead of strict matching.

# 🔹 Real-world analogy

# Imagine distributing candies to kids:

# Without *: You must know exactly how many kids are there.

# With *: You can give the first two kids one candy each, then say:
# “The rest of the candies, just give them all to the last kid holding the bag (*rest).”

# 🔹 Example: function arguments
# def first_two_students(s1, s2, *others):
#     print("First:", s1)
#     print("Second:", s2)
#     print("Others:", others)

# first_two_students("Ali", "Wahab", "Ahmad", "Sara")


# Output:

# First: Ali
# Second: Wahab
# Others: ('Ahmad', 'Sara')


# Here *others collects the remaining arguments into a tuple.

# ✅ Answer in one line:
# We apply * so that we can flexibly unpack sequences of varying length, without knowing exactly how many elements there are.
s1,s2,s3=keys
print(s1,s2,s3)
tup=(1,2,3,4)
a,b,*rest=tup
print(a,b,rest[0])




# ChatGPT said:

# Good catch 🚀 — you saw me use *rest in unpacking.
# Let’s break it down carefully.

# 🔹 Normal unpacking
# keys = ["s1", "s2", "s3"]
# a, b, c = keys
# print(a, b, c)   # s1 s2 s3


# Here, the number of variables must match the number of elements in the list.
# If not → ValueError.

# 🔹 Extended unpacking with *

# Python lets you use a *variable to catch “the rest” of the values.

# Example:

# keys = ["s1", "s2", "s3"]

# a, b, *rest = keys
# print(a)     # s1
# print(b)     # s2
# print(rest)  # ['s3']


# Here:

# a = "s1"

# b = "s2"

# rest = ["s3"] (a list containing whatever is left)

# 🔹 More examples
# Take first and last:
# a, *middle, c = [10, 20, 30, 40, 50]
# print(a)      # 10
# print(middle) # [20, 30, 40]
# print(c)      # 50

# Take only first:
# a, *rest = [1, 2, 3, 4]
# print(a)     # 1
# print(rest)  # [2, 3, 4]

# Take only last:
# *rest, b = [1, 2, 3, 4]
# print(rest)  # [1, 2, 3]
# print(b)     # 4






























# ChatGPT said:

# Great follow-up 👍

# 🔎 What .items() does

# In Python, when you call:

# my_dict.items()


# you get a special view object that contains all the key–value pairs from the dictionary as tuples.

# ✅ Example
# my_dict2 = {"shampoo": "cosmetics", "soap": "cosmetics"}

# print(my_dict2.items())


# Output (something like):

# dict_items([('shampoo', 'cosmetics'), ('soap', 'cosmetics')])


# So .items() turns your dictionary into an iterable list of tuples:

# [("shampoo", "cosmetics"), ("soap", "cosmetics")]

# ✅ Why useful in loops

# Because now you can safely unpack both the key and value:

# for item, itemType in my_dict2.items():
#     print(item, itemType)


# Output:

# shampoo cosmetics
# soap cosmetics

# ⚙️ Quick comparison

# my_dict2 → iterates over keys only

# my_dict2.keys() → same as above, explicit

# my_dict2.values() → iterates over values

# my_dict2.items() → iterates over (key, value) pairs

# 👉 In short:
# .items() = gives you both key and value together in a tuple → so you can unpack them directly in a loop.

# Do you want me to also show you how .items() behaves if the dictionary has more complex values (like lists or other dicts)?