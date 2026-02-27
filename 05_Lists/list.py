products = [
    "Mouse",
    "Headphones",
    "Bottle",
    "Shoes",
    "Lamp"
]
print(products[0])
print(products[-1])
print(products[1])
print(products[1:4])
print(products[0::2])
print(products[::])
print(products[-1::-1])

#problem
# products[1:2]='shampoo'
print(products)
#solution
products[1:2]=['shampoo']
print(products)
print(['shampoo'])
print(products[1:2])

# If start == stop, it doesn’t select anything → insertion point.
# products[1:1] is an empty slice at index 1.
# It does not select any elements, but it marks the “spot” between index 0 and index 1.
print('\nNew thing started\n')

print(products[1:1])
products[1:1]=['white']
print(products)
products[1:2]=[]
print(products)
# Empty slice → “insertion point”
# Non-empty list assigned → inserts elements
# if you got empty list and you also assign empty list it does nothing

if('shampoo' in products):
    print('shampoo is in my order')
    
    
    
#insertion techniques
 
print("\ninsertion techniques \n")
#insertion at end
products.append('BAG')
print('after adding bag at end : ',products)
#insertion anywhere
products.insert(1,'pencil')
print('after adding pensil at 1 index : ',products)
#insertion of multiple elements at end means extending
products.extend(['jug',"table"])
print('after extending the list : ',products)



#deletion techniques

print("\ndeletion techniques \n")
#deletion from end and getting that value
deleted_ele=products.pop()
print("deleted element is \"",deleted_ele,'\"\nlist is ',products)
#deletion any element by name
products.remove("shampoo")
print('removing second index with name products : ',products)
#using del keyword
del products[0]
print('removing 0 index using del keyword products : ',products)


#copying
#first way using slicing
print("\nFirst way of copy")
l1=[1,2,3]
# l2=l1 when you do this then l2 and l1 started pointing same list changing one list other will automatically change therefore we use other way to copy
l2=l1[:]
print(l1 is l2)
print('l1 : ',l1)
print('l2 : ',l2)
#second way using copy function
print("\nSecond  way of copy")
l3=[4,5,6]
l4=l3.copy()
print(l3 is l4)
print('l3 : ',l3)
print('l4 : ',l4)



#list comprehension

# 🔹 Step-by-Step Walkthrough

# Iteration starts: take numbers from range(5) → 0, 1, 2, 3, 4.

# Apply filter if (x < 3):

# Keep 0, 1, 2

# Discard 3, 4

# For each kept number, compute expression:

# 0 → even → 0**2 = 0

# 1 → odd → 1

# 2 → even → 2**2 = 4

# Append results to list:

# Final list = [0, 1, 4]

SQUARE_OF_NUMBERS=[x**2 if(x%2==0) else x for x in range(5) if(x<3)  ]


print(SQUARE_OF_NUMBERS);


#another way to intialize

list5=list((1,2,3,4));
print(list5)
for key,value in enumerate(list5):
    print(key,value)

print(enumerate(list5))
# 🔹 General Execution Order

# A list comprehension has this structure:

# [ <expression with optional if...else>  for item in iterable  if <filter condition> ]


# 👉 The order of execution is:

# Pick an item from the iterable (for x in range(5))

# Check the filter condition (after the loop) (if x < 3)

# If False → skip this item.

# If True → continue.

# Evaluate the expression (with its if...else, if any)
# (x**2 if (x % 2 == 0) else x)

# So:

# First: iterate

# Then: filter (if after for)

# Finally: compute expression (if...else inside expression)













# Perfect 👌 You just hit one of the most useful built-ins in Python: enumerate().

# 🔎 What enumerate() does

# enumerate(iterable) takes any iterable (like a list, tuple, string) and returns pairs of:

# (index, element)


# where:

# index is the position in the iterable (starting at 0 by default),

# element is the actual item.

# ✅ Example with your code
# list5 = [1, 2, 3, 4]

# for key, value in enumerate(list5):
#     print(key, value)


# Output:

# 0 1
# 1 2
# 2 3
# 3 4


# So:

# key = index (0, 1, 2, 3)

# value = item (1, 2, 3, 4)

# ⚙️ You can also start from a custom index
# for key, value in enumerate(list5, start=1):
#     print(key, value)


# Output:

# 1 1
# 2 2
# 3 3
# 4 4


# 👉 In short:
# enumerate() = a shortcut that gives you both index + value in a loop.

# Would you like me to also compare this with the manual way (using range(len(list5))) so you see why enumerate() is preferred?