#导包
from sklearn.neighbors import KNeighborsClassifier
#实例化
model=KNeighborsClassifier(n_neighbors=3)
#训练分为两步准本数据，训练数据
#准备数据
x_train=[[1],[2],[3],[4]]#为什么多维，特征不止一个多个特征
y_train=[0,0,1,1]#为什么一维数组预测的标签只有一个
#训练数据
model.fit(x_train,y_train)
#预测数据:准备陌生的数据，每条数据一个特征
x_test=[[4],[2]]
y_pred=model.predict(x_test)
print(y_pred)