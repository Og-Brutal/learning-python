# Polymorphism of operators



def multiply(s1,s2):
    return s1*s2

print(multiply(4,5))
print(multiply(4,"5"))
print(multiply("5",3))


# only + and * is polymorphised and - / are not 
# polymorphised means + can add integerer float or string