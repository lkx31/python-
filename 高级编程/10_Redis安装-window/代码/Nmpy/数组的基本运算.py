import numpy as np

a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])
print("数组a:", a)
print("数组b:", b)
#算数运算符+-*/
print("数组a+b:", a + b)
print("数组a-b:", a - b)
print("数组a*b:", a * b)
print("数组a/b:", a / b)
#平方和开方
print("数组a的平方:", a ** 2)
print("数组a的开方:", np.sqrt(a))
#三角函数
print("数组a的正弦:", np.sin(a))
print("数组a的余弦:", np.cos(a))
print("数组a的正切:", np.tan(a))
#逻辑运算符
print("数组a的逻辑非:", ~a)
print("数组a的逻辑与:", a & b)
print("数组a的逻辑或:", a | b)
print("数组a的逻辑异或:", a ^ b)
#比较运算符
print("数组a的比较:", a == b)
print("数组a的比较:", a > b)
#矩阵的乘法
print("****"*20)
arr1=np.array([1,2],[3,4])
arr2=np.array([5,6],[7,8])
print(arr1)
print(arr2)
print(arr1*arr2)