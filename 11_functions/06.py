from functools import reduce

cube =lambda x:x**3
cube2=cube(3)
print(cube(3))
print(cube2)

def fun3(x):
    return x%2==0


# using lambda and simple funcation as callback function
list1=[1,2,3,4,5,6,7,8,9,10]
filteredList=list(filter(lambda x:x%2==0,list1));
print(filteredList)
def red(x,y):
    return x+y
reducedList=reduce(red,list1)
print(reducedList)


# returning functions and assigning their refrences
def fun2():
    return 'returned'

def fun1():
    return fun2
tum=fun1;
print(fun1()())
print(tum());


    
