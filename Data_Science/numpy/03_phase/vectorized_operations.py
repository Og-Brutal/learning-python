import numpy as np 


vector1=np.array([1,2,3,4])
vector2=np.array([5,6,7,8])

print("sum of two vectors : ",vector1+vector2)
print("multiplication of two vectors : ",vector1*vector2)

print("dot product of two vectors : ",np.dot(vector1,vector2))

print("angle between two vectors : ",np.dot(vector1,vector2)/(np.linalg.norm(vector1)*np.linalg.norm(vector2)))

# so the dot prodyuct tells that how the vector ditrection if it is large value positive then it means they are in same direction more similar
# if it is zero means they are perpendicular to each and both vectos are unrelated 
# if negative it means they are in opposite direction simitlare in opposite direction 

# angle also tell the same thing
# angle between 0<theta<=90 similar
# angle  theta==90 unrealted
# angle between 90<theta<=180 opposite direction (similar in opposiite direction)



# vectorization
print("\n\nVectorization and Broadcastingn\n")


# broadcasting
print("1)broadcasting\n")

matric=np.array([[1,2,3]
                ,[4,5,6]
                ,[7,8,9]])

print("Scalar multipliaction (matric*4):",matric*4)

# vectorization
print("2)vectorization\n")

# when you use numpy.vectorize, the function you pass must return a value for each input, because vectorize applies it element-wise and collects the results into an array of the same shape.

def py_even_odd(num):
    if num%2==0:
        return True
    else:
        return False

vec_even_odd=np.vectorize(py_even_odd)

print(vec_even_odd(matric))




