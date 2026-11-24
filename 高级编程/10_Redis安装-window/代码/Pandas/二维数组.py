import pandas as pd
#从字典创建二维数组
data = {
    '姓名': ['张三', '李四', '王五', '赵六'],
    '年龄': [25, 30, 35, 28],
    '城市': ['北京', '上海', '广州', '深圳'],
    '工资': [5000, 7000, 6000, 8000]
}
df1=pd.DataFrame(data)
print(df1)
#从列表创建二维数组
list1=[
    ['张三',25,'北京',5000],
       ['李四',30,'上海',7000],
       ['王五',35,'广州',6000],
       ['赵六',28,'深圳',8000]
]
df2=pd.DataFrame(list1)
print(df2)
print("****"*20)
df3=pd.DataFrame(list1,columns=['姓名','年龄','城市','工资'])
print(df3)
df4=pd.DataFrame(list1,index=['a','b','c','d'])
print(df4)
print("****"*20)
print(df3.dtypes)
print(df4.index)
print(df4.shape)

data5 = {
    "id": ['p1', 'p2', 'p3', 'p4', 'p5'],
    "name": ['小米', '华为', '苹果', '橘子', '菠萝'],
    "price": [999, 9999, 2, 3, 2],
}
df5 = pd.DataFrame(data5)
df5=pd.DataFrame(data5,index=['a','b','c','d','e'])
print(df5)