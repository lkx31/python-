import pandas as pd
import numpy as np
#创建一个Series对象
s1= pd.Series([1, 3, 5, np.nan, 6, 8])
print(s1)
#从字典创建数组
s2=pd.Series({'a': 1, 'b': 2, 'c': 3})
print(s2)
#从普通的列表转换成数组,默认索引从0开始如果没有索引名称默认使用索引
s3=pd.Series([1,2,3,4,5],index=['a','b','c','d','e'])

print(s3)