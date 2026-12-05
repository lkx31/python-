# 环境自检：能跑通就说明环境没问题
import sys
import numpy, pandas, sklearn, matplotlib

print("Python 版本   :", sys.version.split()[0])   # 实测 3.10.9
print("numpy 版本    :", numpy.__version__)        # 实测 1.23.5
print("pandas 版本   :", pandas.__version__)       # 实测 2.0.3
print("sklearn 版本  :", sklearn.__version__)      # 实测 1.7.2
print("matplotlib 版本:", matplotlib.__version__)  # 实测 3.7.1

# 再做一个 3 行的小验证：数据是 y = 2x，看模型能不能学出"2"
from sklearn.linear_model import LinearRegression
model = LinearRegression().fit([[1], [2], [3]], [2, 4, 6])
print("学到的权重:", model.coef_)       # 实测 [2.]
print("学到的偏置:", model.intercept_)  # 实测 8.88e-16（也就是 0）