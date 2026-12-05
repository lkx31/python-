#导包
from sklearn.neighbors import KNeighborsRegressor
#实例化
model=KNeighborsRegressor(n_neighbors=3)
#训练数据
#准备数据
x_train=[[0,0,1],
         [1,1,0],
         [3,10,10],
         [4,11,12]]
y_train=[0.1,0.2,0.3,0.4]
#训练数据
model.fit(x_train,y_train)
#预测数据
x_test=[[3,11,10]]
y_pred=model.predict(x_test)
print(y_pred)

#在预测数据中计算的过程
#1计算出未知数据集与训练集的一个距离
"""
x_test-x_train
sqrt((3-0)**2+(11-1)**2+(10-10)**2) -->1.4142135623730951
sqrt(3-1)**2+(11-1)**2+(10-10)**2) -->2.23606797749979
sqrt((3-3)**2+(11-11)**2+(10-10)**2) -->0.0
sqrt((3-4)**2+(11-11)**2+(10-12)**2) -->1.4142135623730951

#按照值 进行排序

"""