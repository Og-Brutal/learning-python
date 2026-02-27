import numpy as np



print("Indexing and Slicing(1d array)\n")
array=np.array([1,2,3,4,5,6,7,7,8,9,10])

print("first element is : ",array[1])
print("slicing  from (2,6) : ",array[2:6])
print("slicing  from (2,6) with jumps: ",array[2:6:2])
print("slicing  from (-3,-8) with negative indexing: ",array[-3:-8:-1])



print("\n\nIndexing and Slicing(2d array)\n")

arr_2d=np.array([[1,2,3]
                 ,[4,5,6]
                 ,[7,8,9]])

print("accessing elemnt of matric 2 sceond row last element : ",arr_2d[1,2])
print("accessing third row only : ",arr_2d[2])
print("accessing third column only : ",arr_2d[:, 2])#:(means all rows elements)
# print("accessing third column only : ",arr_2d[:, 2:])#:(means all rows elements)



print("\n\nSorting\n")

unsorted_1d=np.array([4,7,2,6,9,3,3,2,1])
sorted_1d=np.sort(unsorted_1d)

print("Unsorted array(1d) : ",unsorted_1d)

print("Sorted array : ",sorted_1d)


unsorted_2d=np.array([[3,1]
                      ,[2,2]
                      ,[1,3]])
# axis=0 for sorting the columns and 1 for sorting the rows 
sorted_2d=np.sort(unsorted_2d,axis=0)

print("Unsorted array(2d) : ",unsorted_2d)

print("Sorted array : ",sorted_2d)

print("\n\nFiltering\n")

# 🔹 Technique 1 — Direct Boolean Filtering
# python
# Copy code
# filtered = for_filtering[for_filtering > 3]
# What happens:
# for_filtering > 3 creates a boolean array:

# mathematica
# Copy code
# [False False False  True  True  True  True  True  True  True  True  True]
# That boolean array is used immediately inside [] to select elements.

# ✅ Simple
# ✅ One line
# ✅ Most commonly used
# 🔹 Technique 2 — Mask Variable Filtering
# python
# Copy code
# mask = for_filtering > 5
# print(mask)
# print(for_filtering[mask])
# What happens:
# First you store the boolean condition in a variable called mask.

# Then you pass that mask into the array indexing.


# Example mask:

# mathematica
# Copy code
# [False False False False  True  True  True  True  True  True  True  True]

for_filtering=np.array([1,2,3,5,6,7,712,34,56,23,12,67])

filtered=for_filtering[for_filtering>3]

print("Unfiltered Array : ",for_filtering)
print("filtered Array : ",filtered)


print("\n\nFiltering with masks\n")
# [1,2,3,5,6,7,712,34,56,23,12,67]

mask=for_filtering>5
print(mask)
print("filtered numbers using mask",for_filtering[mask])

print("\n\nFancy Indexing vs np.where()\n")
# [1,2,3,5,6,7,712,34,56,23,12,67]

# indexs=[0,2,3]

indexs=[0,0,3]


print("fancy indexing result : ",for_filtering[indexs])

# ChatGPT said:
# In NumPy, the where clause (function) — np.where() — is used to:

# 👉 select values based on a condition, or
# 👉 get indices where a condition is true.

# It is very powerful and widely used in data processing.

# Let’s break it down clearly 👇

# 🔵 What is np.where()?
# General form:

# python
# Copy code
# np.where(condition, value_if_true, value_if_false)
# condition → Boolean expression

# value_if_true → used where condition is True

# value_if_false → used where condition is False

# 📌 Example 1 — Replace Values Using Condition
# python
# Copy code
# import numpy as np

# arr = np.array([10, 3, 25, 7, 1])

# result = np.where(arr > 10, 100, 0)

# print(result)
# ✅ Output:
# css
# Copy code
# [  0   0 100   0   0]
# 👉 Means:

# If element > 10 → put 100

# Else → put 0

# 📌 Example 2 — Get Indices Where Condition is True
# If you only pass one argument, NumPy returns indices:

# python
# Copy code
# arr = np.array([10, 3, 25, 7, 1])

# idx = np.where(arr > 10)

# print(idx)
# ✅ Output:
# css
# Copy code
# (array([2]),)
# 👉 Index 2 has value 25.

# 📌 Example 3 — Modify Original Array
# python
# Copy code
# arr[arr < 5] = 0
# This is similar to:

# python
# Copy code
# arr = np.where(arr < 5, 0, arr)
# 📌 Example 4 — Multiple Conditions
# Use nested np.where():

# python
# Copy code
# arr = np.array([5, 15, 25])

# res = np.where(arr < 10, "low",
#                np.where(arr < 20, "medium", "high"))

# print(res)





# np.where()
# [1,2,3,5,6,7,712,34,56,23,12,67]
where_result=np.where(for_filtering>5)
# where_result is array of indexes that is fulfilling this condition for_filtering>5 where_result[0]=array of indexes and where_result also same because variable store the first index if array
print("where cluase result : ",for_filtering[where_result])



print("\n\nMaking array using  np.where()\n")
# np.where() is used for replacing values of array but not removing for removing use the new_arr=arr[numbers%2==0]
simple_array=np.arange(1,11)
new_arr=np.where(simple_array%2==0,simple_array*2,simple_array)
print("simple array is : ",simple_array)
print("new array(even becomes double) is : ",new_arr)


# Yes ✅ — all major NumPy indexing techniques work on 2D arrays and higher-dimensional tensors, including:

# Slicing

# Boolean masking

# Fancy indexing

# np.where()

# Integer indexing

# Ellipsis (...)

# But the shape of the result depends on HOW you index.

# Let’s go step by step 👇

# 🔵 Indexing Works on Any Dimension
# If you have:

# python
# Copy code
# arr = np.array([[1, 2, 3],
#                 [4, 5, 6]])
# 📌 1️⃣ Slicing → usually keeps dimensions
# python
# Copy code
# arr[:, 1:]
# Result (2D):

# lua
# Copy code
# [[2 3]
#  [5 6]]
# 👉 Still 2D.

# 📌 2️⃣ Boolean Masking → usually becomes 1D
# python
# Copy code
# arr[arr > 3]
# Result (1D):

# csharp
# Copy code
# [4 5 6]
# 👉 Flattens selected elements into 1D.

# 📌 3️⃣ Fancy Indexing → shape depends on index arrays
# python
# Copy code
# arr[[0, 1], [1, 2]]
# Result (1D):

# csharp
# Copy code
# [2 6]
# Because you selected individual element positions.

# 📌 4️⃣ Fancy Indexing with rows only
# python
# Copy code
# arr[[0, 1]]
# Result (2D):

# lua
# Copy code
# [[1 2 3]
#  [4 5 6]]
# 👉 Selected whole rows → stays 2D.

# 📌 5️⃣ np.where() (replacement)
# python
# Copy code
# np.where(arr > 3, arr, 0)
# Result (2D):

# lua
# Copy code
# [[0 0 0]
#  [4 5 6]]
# 👉 Same shape.

# 📌 6️⃣ Integer Indexing → reduces dimension
# python
# Copy code
# arr[0]
# Result (1D):

# csharp
# Copy code
# [1 2 3]
# 👉 One dimension removed.

# 📌 7️⃣ Mixed indexing
# python
# Copy code
# arr[0, 1:]
# Result (1D):

# csharp
# Copy code
# [2 3]


print("\n\nAddition and Deletion 1d\n")
# addition
a=np.array([1,2,3])
b=np.append(a,4)
print("original : ",a)
print("new : ",b)

# concatination
# concatinate function accepts the tuple or list
c=np.concatenate([a,b])
print("concatination result : ",c)

# deletion
# for multiple indeices np.delete(a,[1,2,4])
# new_arr = np.delete(a, np.arange(1, 6, 2))
d=np.delete(a,2)


print("original : ",a)
print("new : ",d)



print("\n\nAddition and Deletion 2d\n")
# in 2d array whether whole row will deleted or column beacuse we have to reamin the shape of matric or tensor ramin same

# addition

arr2d=np.array([[1,2]
                ,[3,4]])
new_row=np.array([[5,6]])
# addition row wise

new_arr2d=np.vstack((arr2d,new_row))
print("original : ",arr2d)
print("new : ",new_arr2d)

# addition column wise
new_col=np.array([[7],[4],[7]])

new_arr2dd=np.hstack((new_arr2d,new_col))
print("original : ",new_arr2d)
print("new : ",new_arr2dd)

# deletion 
x=np.array([[1,2]
            ,[3,4]
            ,[5,6]])

y=np.delete(x,1,axis=0)
# y=np.delete(x,1,axis=1)
print("original : ",x)
print("new : ",y)
