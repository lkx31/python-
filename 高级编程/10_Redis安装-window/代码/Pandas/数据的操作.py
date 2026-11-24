import pandas as pd
import numpy as np
df=pd.read_csv('shuju.txt')
print(df)
print("*"*20)
# 检查缺失值
print(df.isnull())
print("*"*20)

# 统计缺失值
print(df.isnull().sum())
print("*"*20)

# 删除缺失值

print(df.dropna())
print("*"*20)
#删除全部缺失值的行
print(df.dropna(how='all'))
print("*"*20)
#删除全部缺失值的列
print(df.dropna(axis=1))
#填充缺失值
print(df.fillna(0))
print("*"*20)
