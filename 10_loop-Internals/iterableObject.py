import os
print("Current Working Directory:", os.getcwd())
path=os.getcwd();
list1=[1,2,3]
r1=iter(list1)
r2=list1.__iter__()
print(r1 is r2)
print(next(r1))
fr = open("/home/wahab/Downloads/Python/10_loop-Internals/wahab.txt", "r")

# use raw string for url and paths avoiding esacpe errror due to \
nfr=iter(fr)
print(nfr is fr.__iter__())
# print(nfr.__next__())
# print(nfr.__next__())
# print(nfr.__next__())
# print(nfr.__next__())
print(fr.readline())
print(fr.readline())
print(fr.readline())
print(fr.readline())
# readline handle exceptionof nothing beautifully therefore we use it 
# but if we wrtie __next__() then you will unhandled exception



# the nfr and fr and fr.__iter__() are pointing to same refrence because it is is iterator already  so when we call these functions on iterator the
# iterator return it self again and again 
# but in case of lists the variable is iterable not iterator but when call iter(list) or list.__iter__() it returns the iterator object every time new

# Here’s what actually happens under the hood:

# Python sees iter(list).

# It checks if the object (list) has a __iter__() method.

# Yes, Python’s built-in list type does implement __iter__().

# So, list.__iter__() is called automatically.

# That returns a list iterator object (<list_iterator>).

# You can then call next(it) repeatedly to get values.





# What it means that “a file object is its own iterator”
# 1. Iterables vs Iterators

# An iterable: has __iter__() that gives you a new iterator each time (list, tuple, str, etc.).

# An iterator: has both __iter__() and __next__(). Calling __iter__() just returns itself.

# 2. Lists example (iterable, not iterator)
# nums = [1, 2, 3]

# it1 = iter(nums)      # new iterator object
# it2 = iter(nums)      # another new iterator object

# print(it1 is it2)     # False


# Each iter(nums) call makes a fresh list_iterator.

# Lists don’t know “where they are” in iteration, so they need a separate iterator object to keep track.

# 3. Files example (iterator already)
# f = open("wahab.txt")

# it1 = iter(f)       # returns the file object itself
# it2 = f.__iter__()  # also returns the same file object

# print(it1 is it2)   # True
# print(it1 is f)     # True


# A file object already knows where it is in the stream (it has an internal file pointer).

# So it doesn’t need to create a new iterator.

# Instead, f.__iter__() just returns self (the same file object).

# 4. Why?

# Because reading from a file is inherently sequential.

# The file keeps an internal pointer (like: "I’m currently at byte 120 in this file").

# Each next(f) reads the next line and moves the pointer forward.

# You can’t “restart” iteration without explicitly resetting (f.seek(0)).

# That’s different from lists/strings, where you can restart iteration anytime because they’re stored entirely in memory.

# 🔹 Summary

# List/tuple/set/str: Iterables → iter() makes a new iterator each time.

# File: Already an iterator → iter(file) just returns file itself.

# That’s why in your test:

# nfr = iter(fr)
# print(nfr is fr.__iter__())   # True


# both sides point to the same file object.

# 👉 Do you want me to show you the actual C-Python source code that makes file.__iter__() just return self? (it’s super short and will prove this design choice).