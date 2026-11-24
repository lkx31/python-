import pandas as pd
import numpy as np

# 创建示例DataFrame
data_list = [
    ['张三', 25, None, 5000],
    ['李四', 30, np.NAN, 7000],
    ['王五', 35, pd.NA, 6000],
    ['赵六', 28, np.nan, 8000]
]
df=pd.DataFrame(data_list,columns=['姓名','年龄','城市','工资'],index=['a','b','c','d'])
print(df)
print("****"*20)
#获取前几行的数据
df1=df.head(2)
print(df1)
print("****"*20)
#获取后几行的数据
df2=df.tail(2)
print(df2)
print("****"*20)
#描述数据
df3=df.describe()
df.info()
print("**"*20)
#选择数据按列名称
df5=df[['姓名','城市']]
print(df5)
print("**"*20)
#选择数据按照行来取
df6=df.loc[['a','b']]
print(df6)
print("**"*20)
#选择数据按照行(标签)索引来取
df7=df.iloc[[0,1]]
print(df7)
print("**"*20)
#按照索引切片loc
df8=df.loc['a':'c']
print(df8)
#按照索引切片iloc
df9=df.iloc[0:2]
print(df9)
#获取第一列数据loc(行，列)
df10=df.loc[ : ,'姓名']
print(df10)
#获取第一列数据iloc(行，lie)
df11=df.iloc[ : ,0]
print(df11)
print("***20"*20)
# 需求: 获取第1列和第4列数据loc
df12=df.loc[ : ,['姓名','工资']]
print(df12)
print("***20"*20)
# 需求: 获取第1列和第4列数据iloc
df13=df.iloc[ : ,[0,3]]
print(df13)
print("***20"*20)
# 需求: 获取前3列数据
df14=df.loc[ : ,'姓名':'城市']
print(df14)
print("***20"*20)
# 需求: 获取前3列数据
df15=df.iloc[:,0:3]
print(df15)