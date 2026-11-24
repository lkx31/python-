import numpy as np

#创建数组
arr1=np.array([1,2,3,4,5,6,7,8,9])
print(arr1)

arr2=np.array([[1,2,3],[4,5,6]])
print(arr2)

#创建特殊数组
zeros_arr=np.zeros((3,4))
print(zeros_arr)
#全1数组
one_arr=np.ones((2,3))
print(one_arr)
#创建序列数组
range_arr=np.arange(0,10,2)
print(range_arr)
#等分数组
linspace_arr=np.linspace(0,1,2)
print(linspace_arr)
#随机数数组
random_arr=np.random.rand(3,3)
print(random_arr)
#创建正太分布
normal_arr=np.random.randn(3,3)
print(normal_arr)

#查看维度
print(arr1.ndimx)