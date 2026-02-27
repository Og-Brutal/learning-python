# dict={
#     "name":"wahab"
# }

# obj=dict.items();
# obj2=obj.__iter__();
# print(obj2.__next__());
# print(obj)

# first case when you know how many keyword arguments can passed

# you can pass the keyword arguments like this means you can say that this paramter value="this" and this value will assign to that paramter with seeing order of 
# paramters.you can use other name as keyword argument like in this case you can not say  that print_kwargs(roll="this") use same parameter name

# CODE 

# ---------------------------------------------
# def print_kwargs(name,roll_no):
#     print(name,roll_no)

# print_kwargs(roll_no="23f3043", name="wahab")
# ----------------------------------------------

# second case when you did not know how many keyword arguments can passed
# **KWARGS is dictionary
# you can not pass any thing after **kwargs
def print_kwargs2(power,**kwargs):
    print(**kwargs)
    for key,value in kwargs.items():
        print(key,value)
    print(power)

print_kwargs2(name="wahab",power="laser")


# dict3={"name":"wahab"}
# print(dict3)
# l1=[1,2,3]
# print(*l1)


# * unpacks the iterables
# ** it unpacks the dictionary for passing as keyword arguments

def print_api(state,weather):
    print(state,weather);

dict={
    "state":"pk",
    "weather":"31.6"
}
print_api(**dict)