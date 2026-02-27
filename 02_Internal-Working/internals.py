# whenever we make numbers or strings lists or anything a referenced object is created and we got its reference
# python make some optmization itself like if you write x=10 then y=10
# python will not make new object for y=10 but it give reference of x's object to y so both will point to smae object
# numbers and strings are immutable so python did not make new object for y=10
# but for mutables the python will make new object like for l1=[1,2,3] l2=[1,2,3]
# these l1 and l2 will have different references means two objects will created
# the variable like x,y,l1,l2   will not have data type or something else but reference to object
# but the object in memory has info about datatype
# when you perform some calculation or operation on variables the python convert the reference of variable into value


# case immutables

x=10
y=10
# is tells that x and y are pointing to same object or not
print(x is y)


# and for numbers and string the garbage collector does not collect variable immediately the variable with no refrence will remain for sometime
a=300
print(id(a))
a='wahab'
print(a,id(a))
b=300
print(id(b))
# so in this code the refrence to 300 is zero when i assign a to 'wahab' but when asssign 300 b the address from id is same means the heading is correct for strings and number also for others



# case mutables

l1=[1,2,3]
l2=[1,2,3]
print(l1 is l2)
# it will false because they are mutable when you assign same array to other variable like this example new object will created for this array 
# because the array can be muttable so if we did not do this then changing l1 l2 will changed so for avoiding this imbeguity python make new object for this


# in this case both l3 and l4 pointing to same refrence sochanging one other also change
l3=[1,2,3]
l4=l3
print(l3)
print(l4)
l3[0]=33
print(l3)
print(l4)
print(l3 is l4)

# in this case the l4 will not change however array is same but i decribe the reason above for this
l3=[1,2,3]
l4=[1,2,3]
print(l3)
print(l4)
l3[0]=33
print(l3)
print(l4)
print(l3 is l4)

print(l3+l4)