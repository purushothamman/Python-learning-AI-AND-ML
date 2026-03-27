#Slicing in 2d array 
import numpy as np  
array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(array)
print(array[0:2, 0:2])  # Slicing the first two rows and first two columns
print(array[1:, 1:])    # Slicing from the second row and second column to the end
print(array[:, 1])     # Slicing all rows and the second column



#slicing in 3d array
array_3d = np.array([[[1, 2, 3], [4, 5, 6], [7, 8, 9]], 
                     [[10, 11, 12], [13, 14, 15], [16, 17, 18]], 
                     [[19, 20, 21], [22, 23, 24], [25, 26, 27]]])
print(array_3d)
print(array_3d[0:2, 0:2, 0:2])  # Slicing the first two layers, first two rows, and first two columns
print(array_3d[1:, 1:, 1:])    # Slicing from the second layer, second row, and second column to the end
print(array_3d[:, 1, 1])     # Slicing all layers and   the second row and second column        

#Different slicing techniques
print(array[::2, ::2])  # Slicing every other row and every other column
print(array[1::2, 1::2])  # Slicing every other row
print(array[::2, 1::2])  # Slicing every other row and every other column starting from the second column
print(array[1::2, ::2])  # Slicing every other row starting from the second row and every other column

#syntax for slicing in 2D array: array[start_row:end_row, start_column:end_column]
#syntax for slicing in 3D array: array[start_layer:end_layer, start_row:end_row, start_column:end_column]    
