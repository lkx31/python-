#导包
from sklearn.preprocessing import StandardScaler
#实例化
scaler=StandardScaler()
#执行变化
#准备数据
data=[[90,2,10,40],
      [60,4,15,45],
      [75,3,13,46]]
#训练数据
scaler.fit(data)#算出并记住每一列的平均值和方差
print(scaler.mean_)#平均值
print(scaler.var_)#标准差
data_new=scaler.transform(data)#x' = (x - 平均值) / 标准差

data_new2=scaler.fit_transform(data)
print(data_new)
print(data_new2)

'''
在scaler.fit(data)中计算执行
#1找出当列的特征最大值和最小值
scaler.transform(data)计算公式
x'=(x-min)/(max-min)
#2计算出x'


'''