import numpy as np

#提供一个一维数组到12
array1d=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print(array1d)
print(array1d.ndim)
print(array1d.shape)
print("*****"*20)
#维度可以进行转换 重塑形状
arr1=array1d.reshape(3,4)
print(arr1)
print(arr1.ndim)
print(arr1.shape)
print("*****"*20)
#转置
arr2=arr1.T
print(arr2)
print(arr2.ndim)
print(arr2.shape)
print("*****"*20)
#展平
arr3=arr1.flatten()
print(arr3)
print(arr3.ndim)
print(arr3.shape)
print("*****"*20)
#需要一个三行五列的二维数组
array1d=np.resize(array1d,(3,5))
print(array1d)
print(array1d.ndim)
print(array1d.shape)