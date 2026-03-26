import numpy as np 

"""
Introduction to numpy by some basic code 

array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(type(array))
print(array)
array = array * 2
print(array)
print(array.ndim)

"""

# 0D array
a = np.array(42)
print(a)
print(a.ndim)
# 1D array
b = np.array([1, 2, 3, 4, 5])
print(b)
print(b.ndim)
# 2D array
c = np.array([[1, 2, 3], 
              [4, 5, 6],
              [7, 8, 9]])
print(c.shape)
print(c)
print(c.ndim)
print(c[1, ])
# 3D array      
d = np.array([[[1, 2, 3], [4, 5, 6], [7, 8, 9]], 
              [[10, 11, 12], [13, 14, 15], [16, 17, 18]], 
              [[19, 20, 21], [22, 23, 24], [25, 26, 27]]])
print(d) 
print(d.ndim)  
print(d.shape)

# Multidimensional array indexing   using the same 3D array
number = d[1,2,0]
print(number)