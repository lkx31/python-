import numpy as np
arr=np.array([1,2,3,4,5,6,7,8,9,10])
print(arr)
print(np.sum(arr))
print("求和：",np.sum(arr,axis=0))#0代表列
print("求和：",np.sum(arr,axis=1))#1代表行
print("平均值：",np.mean(arr))
print("最大值：,np.max(arr))")
print("方差：",np.var(arr))
print("标准差：",np.std(arr))