# Multiple returns


import math


def circleStatus(radius):
    area=math.pi*radius**2
    circumference=2*math.pi*radius**2
    return area,circumference

result=circleStatus(3)
print(result)
print(type(result))
a,c=circleStatus(3)
print(f'Area : {round(a,2)}',f"Circumference : {round(c,2)} ",sep='\n')