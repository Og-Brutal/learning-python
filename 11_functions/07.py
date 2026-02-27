# *args different number of paramters passed on calls
# args is tuple 

# if you define paramter after *args then you must handle it as keyword argument
def sum1(a,b,*args,d):
    print(*args)
    print(args)
    print(args[0])
    args=(8,9,0)
    return sum(args)

print(sum1(1,2,3,4,5,d=9))
print(sum((1,2,3)))




# nums_list = [1, 2, 3, 4, 5]
# print(sum(nums_list))   # 15
# Using a tuple:

# python
# Copy code
# nums_tuple = (10, 20, 30)
# print(sum(nums_tuple))  # 60
# Using a set:

# python
# Copy code
# nums_set = {5, 10, 15}
# print(sum(nums_set))    # 30
# Using range:

# python
# Copy code
# print(sum(range(1, 6))) # 15  (1+2+3+4+5)
# ✅ Syntax
# python
# Copy code
# sum(iterable, start=0)
# iterable → list, tuple, etc.

# start → optional, adds a value at the beginning (default 0)

# Example:

# python
# Copy code
# print(sum([1, 2, 3], 10))  # 16  (10 + 1 + 2 + 3)