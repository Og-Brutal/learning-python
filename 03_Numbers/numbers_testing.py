import math
import random
from decimal import Decimal
l1=[1,2,3]
l2=[1,2,3]
print(l1+l2)
# + opertor is overloaded  like for string and array
x=4
y=5
z=3
tup=x*7,y*2
print('tuple',tup)

print(2**1000)

print(x<y<z)
print(x<y and y<z)
print(1==2<3)# => (1==2) and (2<3)
print(1==(2<3))# => 1==(2<3)

# floor give you cloest lower number like if you give 3.9 then 3 will answer but when you give -3.9 then -4 will returned
print(math.floor(3.5)) 
print(math.floor(-3.5)) 
# trunc give first  number near to zero
print(math.trunc(2.8))
print(math.trunc(-2.8))
# python has number precision like it will never give you value like 2*e^10 it will give you precise value
print(9999999999999999999999999999999999999999999999+2);
# python has number precision like it will never give you value like 2*e^10 it will give you precise value only if you have both non decimal values
print(9999999999999999999999999999999999999999999999+2.8)


# Complex Numbers
complexNumber=2+3j;
print((complexNumber)*2)
print((complexNumber)+(2+3j))


# bases Concerns
print('bases concerns')
print(0o20) # 0o represents octal numbers 
print(0xFF) # 0x represents hexdecimal numbers 
print(0b10) # 0b represents binary numbers 

print(oct(20))
print(hex(10088757))
print(bin(2))

print(type(oct(64)))

print(int('63', 8))   # Output: 51
# ✅ In short: int('63', 8) means interpret '63' as base-8 (octal) and convert it to decimal → 51.

# bitwise operations
# | single this means bitwise or 
print(2 | 3)
#    10
# or 11
#    11 =>3


# shifting 
number=4
print(number<<2) # 001 =>100

 


# Random
# print random integers of sepicfic ranges last value is inclusive
print(random.randint(1,100))
# print random integers of sepicfic ranges last value is exlusive
print(random.randrange(1,100))

# random choices
chais=['lemon' , 'ginger' , 'masala' , 'mint' ]
print(random.choice(chais))

# shuffling the list
random.shuffle(chais) # it shuffles the list and return none
print(chais)

print(int(0xFF))

# here we have problem

print(0.1 +0.1 +0.1 -0.3)
# solution
print(Decimal('0.1')+Decimal('0.1')+Decimal('0.1')-Decimal('0.3'))


# sets
setone={1,2,3}
# intersection
print(setone & {4,5,6}) # this wil output set() but in real ansswer is {} but empty brackets also called dictionary so therefor python shows as set() for empty set
print(setone & {1})
# union
print(setone | {4,5,6})

print(True is 1) # both have different objects in memory but values are same
print(True + 8)


print(chr(random.randrange(67,100)))