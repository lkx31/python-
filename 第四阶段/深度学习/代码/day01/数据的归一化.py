#导包
from sklearn.preprocessing import MinMaxScaler
#实例化
scaler=MinMaxScaler(feature_range=(0,1))
#执行变化
#准备数据
data=[[90,2,10,40],
      [60,4,15,45],
      [75,3,13,46]]
#训练数据
data_new=scaler.fit_transform(data)
'''
data_new=scaler.fit_transform(data)
等价于是
scaler.fit(data)//找出每一列的最小值 min 和最大值 max
data_new=scaler.transform(data)//x 换算成 x' = (x - min) / (max - min)
'''
print(data_new)
'''
在scaler.fit(data)中计算执行
#1找出当列的特征最大值和最小值
scaler.transform(data)计算公式
x'=(x-min)/(max-min)
#2计算出x'


'''