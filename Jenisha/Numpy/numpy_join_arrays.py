import numpy as np
array_1=np.array([[10,20,30]])
array_2=np.array([[40,50,60]])
print(array_1)
print(array_2)

joined_array=np.concatenate([array_1,array_2])
print(joined_array)

matrix_1=np.array([[1,2],
                   [4,5]])
matrix_2=np.array([[6,7],
                   [8,9]])
print(matrix_1)
print(matrix_2)

joined_matrix_vertical=np.concatenate([matrix_1,matrix_2],axis=0)
print(joined_matrix_vertical)

joined_matrix_horizontal=np.concatenate([matrix_1,matrix_2],axis=1)
print(joined_matrix_horizontal)

stacked_array=np.stack([matrix_1,matrix_2])
print(stacked_array)