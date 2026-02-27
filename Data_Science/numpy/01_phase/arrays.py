import numpy as np


# array from list
print("# ARRAY FROM LIST ")
oneD_Array=np.array([1,2,3])
print("1d array : ",oneD_Array)

twoD_Array=np.array([[1,2,3],[4,5,6]])
print("2d array : \n",twoD_Array)


# difference between array and list
print("\n\n# DIFFERENCE BETWEEN LIST AND ARRAY")

py_list=[1,2,3]
print("python list multiplication : ",py_list*2)


np_array=np.array([1,2,3])
print("numpy array multiplication : ",np_array*2)

# arange function 
print("\n\n# ARANGE FUNCTION ")

array=np.arange(1,11,2)
print("array from arange function : ",array)

# DEFAULT FUNCTIONS 
print("\n\n# DEFAULT FUNCTIONS")
zeroes=np.zeros((2,3))
print("zeroes: \n",zeroes)

ones=np.ones((2,3))
print("zeroes: \n",ones)

full=np.full((2,4),5)
print("full: \n",full)

random=np.random.random((2,4))
print("random: \n",random)

# vector matrix,tensor
print("\n\n# VECTOR MATRIX,TENSOR")

vector=np.arange(12)
print("vector : ",vector)

matrix=np.array([[1,2,3],
                  [4,5,6]])
print("matrix : \n",matrix)


tensor=np.array([[[1,2],
                  [1,2]],
                 [[5,6],
                  [7,8]]])
print("tensor : \n",tensor,"\n dt : ",tensor.shape)



# ARRAY PROPERTIES
print("\n\n# ARRAY PROPERTIES")

arr=np.array([1,2,True])
print("array size : ",arr.size)
print("array dimension : ",arr.ndim)
print("array shape : ",arr.shape)
print("array type : ",arr.dtype)


arr1=np.array([[1,2,3],
               [4,5,6]])
print("\n\narray size : ",arr1.size)
print("array dimension : ",arr1.ndim)
print("array shape : ",arr1.shape)
print("array type : ",arr1.dtype)



# ARRAY METHODS
print("\n\n# ARRAY METHODS")

prac_arr=np.array([1,2,3,4])
reshaped_array=prac_arr.reshape((2,2))
print("Original Array is : \n",prac_arr)
print("Reshaped Array is : \n",reshaped_array)
reshaped_array2=prac_arr.reshape((4))
print("flatened Array is : \n",reshaped_array2)
flatened=reshaped_array.flatten()
print("flatened Array(using flatten function) is : \n",flatened)
ravel=reshaped_array.ravel()
print("raveled array is : \n",ravel)
ravel[0]=9
print("raveled array is : \n",ravel)
print("Reshaped Array is : \n",reshaped_array)