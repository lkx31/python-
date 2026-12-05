# 机器学习零基础复盘｜Day 02–04：线性回归、树模型与聚类

接续 Day 01 的机器学习与 KNN 复盘。学习时先问自己三件事：历史数据里有没有答案？上线要输出什么？模型凭什么做这个判断？

| 课程 | 先学会的思路 | 动手验收 |
|---|---|---|
| Day 02 线性回归 | 用一条可计算的关系预测数值，用损失评估偏差 | 手算一次梯度更新，比较线性回归、SGD 和正则化 |
| Day 03 决策树与集成 | 让模型从样本学出分支规则，再比较组合多棵树的效果 | 手算基尼不纯度，比较单树、随机森林和梯度提升 |
| Day 04 聚类 | 给没有标签的样本分组，并判断分组能否用于业务 | 手推 K-Means，读懂三个指标，给客户簇做画像 |

所有 Python 代码块可分别保存为脚本运行。依赖为 Python 3、numpy、pandas 和 scikit-learn。可复用 Day 01 的虚拟环境，在该环境执行 `python -m pip install numpy pandas scikit-learn`。三个案例直接读取已确认存在的课程 CSV，换电脑时修改脚本中的路径。

## Day 02｜线性回归：怎样从数据里学出一条线？

### 1. 从一次预测理解模型

设身高 x 用厘米表示、体重 y 用千克表示。模型写作 **ŷ = wx + b**。w 是斜率，b 是截距，ŷ 是预测值。例如 w=0.9、b=−93，176 cm 的预测是 0.9×176−93=65.4 kg。参数换一组，预测就变；训练就是用观察数据找一组合适的参数。

一元表示一个特征，多元表示多个特征。若用面积、楼龄、交通距离估价，模型可写成 ŷ = w₁x₁ + w₂x₂ + w₃x₃ + b。固定其他特征时，第 j 列增加一个单位，模型输出变化 wⱼ；这是模型里的关联，实际改变某个因素未必造成相同的变化。标准化后，一个单位对应原列的一个训练标准差，因而系数的解释单位也会变化。

| 数学对象 | 例子 | 代码里常见形状 |
|---|---|---|
| 标量 | 一条预测、一项损失 | 单个数 |
| 向量 | 一条房屋记录或一列预测 | `(特征数,)` 或 `(样本数,)` |
| 矩阵 | 所有房屋样本排成表 | `(样本数, 特征数)` |
| 张量 | 一批彩色图像 | `(批大小, 通道数, 高度, 宽度)` 等 |

把每行特征与权重逐列乘积求和，整体就是 Xw，预测向量为 Xw+b。用身高体重数据体验一下：

```python
from sklearn.linear_model import LinearRegression

X = [[160], [166], [172], [174], [180]]
y = [56.3, 60.6, 65.1, 68.5, 75.0]
model = LinearRegression().fit(X, y)
print("斜率、截距:", model.coef_[0], model.intercept_)
print("176 cm 教学预测:", model.predict([[176]])[0])
```

应得到约 70.30。这 5 条记录用来理解拟合，无法支撑对实际人群体重的可靠预测。

### 2. 损失函数和评估指标

残差这里记为预测减真实，即 e=ŷ−y。误差 −2 和 +4 直接平均会部分抵消。取绝对值或平方后再平均，就能衡量偏离程度。

| 指标 | 误差 −2、+4 时 | 怎样读 |
|---|---|---|
| MAE = 平均绝对误差 | (2+4)/2=3 | 平均绝对偏差，用原单位。预测配送时长时可以直接向业务解释 |
| MSE = 均方误差 | (4+16)/2=10 | 单位平方，重罚大误差，常作为线性回归的拟合目标 |
| RMSE = 均方根误差 | √10≈3.16 | 回到原单位，依然对大误差敏感 |

训练损失负责给优化指方向，报告指标负责回答业务问题。看测试误差时，与训练集均值或中位数预测的基线比较，再拆出高价、低价等子群看残差。预测价格可按费用等级加权或分别分析高估和低估。

### 3. 两种求解办法

**解析求解。** 一元模型最小化平方误差时，让 w、b 的偏导同时为零。整理得 w=Σ(x−x̄)(y−ȳ)/Σ(x−x̄)²，b=ȳ−wx̄。例如 x=[1,2,3]、y=[2,4,6]，均值为 2、4，分子为 4、分母为 2，于是 w=2、b=0。多元时把截距并入全 1 列，记为矩阵 A，得到正规方程 AᵀAθ=Aᵀy。它解释了最小二乘的条件。实践中可直接用 `LinearRegression` 或 `numpy.linalg.lstsq`，避免显式求逆。特征共线会让逆不存在或结果对小扰动敏感。

**梯度下降。** 导数表示局部变化率；偏导是固定其余参数时对某个参数求导；梯度把全部偏导排成向量。以 L=Σ(ŷ−y)²/(2n) 为例，链式法则先对预测求导，再乘预测对参数的导数，得到 ∂L/∂w=Σex/n、∂L/∂b=Σe/n。沿负梯度更新参数。

手算：x=[1,2]、y=[2,4]，从 w=b=0 开始，误差 −2、−4，两个梯度分别为 −5、−3。学习率 0.1 时，更新后 w=0.5、b=0.3，预测变成 0.8、1.3。损失从 5 降到 2.1825；继续迭代才可能接近最优。学习率太大会来回跳甚至发散，太小则慢。特征标准化可以缓解不同列尺度悬殊造成的优化困难。

| 每次更新看多少数据 | 名称 | 特点 |
|---|---|---|
| 整个训练集 | 批量梯度下降 | 梯度稳定，每步计算较重 |
| 一条样本 | SGD 随机梯度下降 | 单步快，轨迹有波动 |
| 一小批样本 | 小批量梯度下降 | 折中并便于向量化，神经网络常用 |

### 4. 多项式和正则化

把 x² 加进特征后，ŷ=w₁x+w₂x²+b 能画出曲线，仍对参数线性。模型太简单时训练和验证都可能差；不断增加高次项后，训练误差可能降低，验证误差却反弹。正则化在误差之外增加代价以限制系数幅度。

- **L1 / Lasso**增加系数绝对值的和，可以把部分系数压到零。相关变量间选谁可能因抽样变化而改变。
- **L2 / Ridge**增加系数平方和，让大系数付更高代价，适合压缩相关特征带来的不稳定。系数通常连续缩小。
- **α**决定惩罚强度，过强会欠拟合。先在训练折做多项式或缩放，再用交叉验证选择 α。系数大小会受特征单位影响，高次项尤其容易造成尺度悬殊。大残差场景也可以验证绝对误差或 Huber 型方法。

下面的实验用相同划分比较不同复杂度，并观察第 10 次模型加惩罚后的变化。

```python
import numpy as np
from sklearn.linear_model import Lasso, LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

rng = np.random.default_rng(42)
X = rng.uniform(-3, 3, (32, 1))
y = 0.5 * X[:, 0] ** 2 + X[:, 0] + 2 + rng.normal(0, 0.6, len(X))
X_train, X_val, y_train, y_val = train_test_split(X, y, random_state=42)
for degree, estimator in [
    (1, LinearRegression()), (2, LinearRegression()), (10, LinearRegression()),
    (10, Ridge(alpha=1.0)), (10, Lasso(alpha=0.06, max_iter=20000)),
]:
    model = make_pipeline(
        PolynomialFeatures(degree, include_bias=False), StandardScaler(), estimator
    )
    model.fit(X_train, y_train)
    print(degree, type(estimator).__name__,
          round(mean_absolute_error(y_train, model.predict(X_train)), 3),
          round(mean_absolute_error(y_val, model.predict(X_val)), 3))
```

两列数字依次为训练、验证 MAE。这次运行中，二次项和十次项的训练 MAE 分别约为 0.40、0.26，验证 MAE 却从 0.35 升到 0.63，体现了更贴合训练数据与更能预测新数据的区别。单个合成实验用于观察机制。若用验证分数选模型，最终报告应另留测试集。

### 5. 实训：在同一批房价数据比较回归方法

`medv` 是数据定义的地区自住房价值中位数，单位为千美元。课程数据仅用于历史教学，包含具有人口种族构造问题的 `b` 字段，下面将其排除。这批旧数据的变量与标签也不适合直接用于现代房贷或定价业务。

```python
import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression, Ridge, SGDRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

data = pd.read_csv(r"D:\heima\wodke\day2\04-数据集\boston.csv")
X, y = data.drop(columns=["medv", "b"]), data["medv"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
models = {
    "中位数基线": DummyRegressor(strategy="median"),
    "最小二乘": make_pipeline(StandardScaler(), LinearRegression()),
    "SGD": make_pipeline(StandardScaler(), SGDRegressor(
        penalty=None, max_iter=5000, tol=1e-4, random_state=42
    )),
    "Ridge": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
    "回归树": DecisionTreeRegressor(max_depth=5, min_samples_leaf=5, random_state=42),
}
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    mse = mean_squared_error(y_test, pred)
    print(name, "MAE/MSE/RMSE:",
          round(mean_absolute_error(y_test, pred), 2), round(mse, 2),
          round(np.sqrt(mse), 2))
```

企业迁移：预测配送时长、仓库能耗或设备用量，先确定预测时点和能拿到的字段。时间序列任务用过去训练、未来验证。上线后按线路或设备类型跟踪误差，关注异常值、季节变化和预测范围外输入。

## Day 03｜决策树：模型自己挑问题

### 6. 分类树和回归树如何长出来

根节点装全体训练样本。枚举候选问题，如“票价 ≤ 30？”，把样本送往左右子节点。计算这次切分能让两边各自变得多纯，选择当前最好的问题。对子节点重复这个过程，达到停止条件后形成叶子。预测时沿条件从根走到叶。

**手算 CART 分类树**：母节点 6 个正例、4 个负例，基尼不纯度 G=1−Σpⱼ²=1−0.6²−0.4²=0.48。某阈值使左侧 4 正 0 负，右侧 2 正 4 负。左 G=0，右 G=1−(2/6)²−(4/6)²=4/9。按人数加权得到切分后 G=4/10×0+6/10×4/9≈0.267，不纯度减少约 0.213。若两个候选切分分别剩下 0.267 和 0.30，当前会选前者。叶子类别通常取占比最大的一类，概率估计来自叶子里的类比例（有权重时使用加权比例）。

**手算平方误差回归树**：目标为 [10,12,20,22]，不切分时叶子均值为 16，平方误差和为 104。切成 [10,12] 与 [20,22]，均值分别为 11、21，总平方误差变为 4。模型输出落在所在叶子的均值，所以单变量回归树的预测像台阶，对训练范围外的趋势外推能力有限。

| 算法 | 常见切分标准 | 结构与输出 |
|---|---|---|
| ID3 | 信息增益 = 父节点熵 − 子节点加权熵，熵为 −Σp log₂p | 经典版本面向分类，可按类别多路划分 |
| C4.5 | 使用增益率，缓解高取值数特征占优势的问题 | 处理连续特征，包含剪枝机制 |
| CART | 分类常用 Gini，平方误差回归用节点误差下降 | 每次二分，支持分类和回归；scikit-learn 的树使用 CART 风格 |

决策树对数值缩放通常不敏感，对阈值规则也容易解释。局部贪心会受少量样本变化影响。类别字段要按库能力编码，缺失值要显式设计处理。树选出的重要字段可以反映预测贡献，无法单靠这点判断因果。

### 7. 剪枝：什么时候该停止问问题？

- **预剪枝**先设约束，例如 `max_depth`、`min_samples_split`、`min_samples_leaf`、`min_impurity_decrease`。训练更快也更易解释，限制过强会少学有价值的结构。
- **后剪枝**先生成较大的树，再以复杂度代价移除收益小的子树。以成本复杂度剪枝为例，比较“叶子不纯度之和 + α×叶子数”，较大的 `ccp_alpha` 一般产生更小的树。可用 `cost_complexity_pruning_path` 查看候选，再用训练内验证选参数。也可提前设定 α 网格，避免借测试集挑树。
- 诊断时一起看训练分、交叉验证分、叶子数和难样本。若验证分接近，可选更浅的树，以便审核和维护。

企业场景：制造企业可用浅树分析缺陷集中在哪些工序条件，供工程师复查；客服可把可解释路径用于升级建议；仓库可用回归树预测拣货工时。上线前按时间或实体划分，并检查每个叶子是否有足够样本。

## Day 03｜集成学习：为什么组合模型会更稳？

### 8. Bagging、随机森林和 Boosting

多个基学习器若经常在同一批样本上犯同样的错，组合很难抵消错误。有一定预测信号、错误又有差异的学习器汇总起来，通常更稳定。Boosting 的经典“弱学习器”常用浅树；在平衡二分类等简化讨论中可理解为略好于随机猜测。

| 方法 | 各模型怎么来 | 怎样合并 | 代表 |
|---|---|---|---|
| Bagging | 有放回重采样，各模型独立训练，可并行 | 回归取均值，分类可投票或平均概率 | Bagging、随机森林 |
| Boosting | 后续模型依赖此前模型的结果，逐轮追加 | 叠加各轮的贡献 | AdaBoost、GBDT、XGBoost、LightGBM、CatBoost |

**有放回抽样**：每次抽完放回。抽 N 次时某样本一次也没被取到的概率为 (1−1/N)ᴺ，大样本下约 36.8%。每棵树的袋外样本不同，可用没见过某条样本的树来预测它并汇总 OOB 得分。它适合独立同分布场景做快速诊断；时间、客户或设备分组验证仍要单独设计。

**随机森林过程**：每棵树通常抽自己的 bootstrap 样本；每个节点再随机选一部分候选特征，减少各棵树之间的相关性。scikit-learn 分类森林平均每棵树的类别概率，然后选平均概率最大的类别；回归则平均树的数值预测。加树通常降低随机波动并增加耗时和内存，森林仍可能过拟合或遭遇数据泄漏。重点理解 `n_estimators`（树的数量）、`max_features`（每节点候选特征）、`max_depth`（树深）和 `min_samples_leaf`（叶子最少样本数）。

**Boosting 过程**：AdaBoost 增加错分样本后续受到的关注，再加权合并基学习器。梯度提升让新树拟合损失的负梯度；平方损失下可直观看成拟合当前残差。例如当前预测 [12,12]，真实 [10,16]，真实减预测的残差是 [−2,4]。假设新树刚好拟合这两个残差，学习率为 0.5，更新预测为 [11,14]。分类中的具体梯度取决于所用损失。树深、学习率、迭代轮数一起决定复杂度，验证集可用于早停。

### 9. 实训：同一测试集比较泰坦尼克号分类

一行是一位乘客，`Survived` 是标签。将原笔记在全数据上填补年龄的步骤改到流水线内，保证每个训练折只用自己的中位数。先看交叉验证，再预留测试集做最终对照。这里保留性别字段用于历史案例，企业高影响决策需要另外核查属性的适用性和群体误差。

```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier

data = pd.read_csv(r"D:\heima\wodke\day3\03-代码\day03\data\train.csv")
numeric = ["Age", "Fare", "SibSp", "Parch"]
categorical = ["Pclass", "Sex", "Embarked"]
X, y = data[numeric + categorical], data["Survived"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
prep = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median"), numeric),
    ("categories", make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    ), categorical),
])
setups = {
    "单树": (DecisionTreeClassifier(random_state=42), {
        "decisiontreeclassifier__max_depth": [3, 6, None],
        "decisiontreeclassifier__ccp_alpha": [0.0, 0.005],
    }),
    "森林": (RandomForestClassifier(
        n_estimators=150, oob_score=True, random_state=42
    ), {"randomforestclassifier__min_samples_leaf": [1, 4, 8]}),
    "梯度提升": (HistGradientBoostingClassifier(random_state=42), {
        "histgradientboostingclassifier__max_leaf_nodes": [7, 15],
    }),
}
folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for name, (estimator, grid) in setups.items():
    search = GridSearchCV(
        make_pipeline(prep, estimator), grid,
        cv=folds, scoring="f1_macro", error_score="raise"
    )
    search.fit(X_train, y_train)
    pred = search.predict(X_test)
    print(name, search.best_params_, "验证 macro F1:", round(search.best_score_, 3))
    print("测试混淆矩阵:", confusion_matrix(y_test, pred, labels=[0, 1]))
    print(classification_report(y_test, pred, zero_division=0))
    if name == "森林":
        forest = search.best_estimator_.named_steps["randomforestclassifier"]
        print("训练集袋外准确率:", round(forest.oob_score_, 3))
```

报告中 precision 问“预测为该类的有多少正确”，recall 问“真实的该类找回多少”，support 是该类在真实数据中的数量。macro F1 让两类等权。OOB 输出这里是准确率，交叉验证用的是 macro F1，两者口径不同。要查看森林的 `feature_importances_`，对齐流水线转换后的字段名；连续或高基数字段可能得到偏高的不纯度重要性。也可以在验证集打乱某列并观察分数下降，相关字段会让这种重要性难以分摊。单树可用 `export_text` 查看路径，画图可用 `plot_tree`。

企业应用：设备故障、服务续约或工单升级这类表格任务，可用逻辑回归或浅树做基线，再比较森林和提升树。比较时固定时间窗口、切分和指标，再核对误报造成的人工复查量、线上延迟和精度波动。模型用于指导行动时，阈值应与业务能处理的量匹配。

## Day 04｜聚类：没有标签时怎么找群体？

### 10. 从相似度到分簇

聚类输入是特征 X，输出是簇编号。KNN 的 K 是找几个已知标签的邻居；K-Means 的 K 是要找几个中心。簇编号 0、1、2 本身没有大小或先后含义，重训后编号也可能交换。用收入和消费习惯聚出来的是消费画像，换成时段和活跃度就可能得到另一种分组。粗聚类可用少数大群做总体策略，细聚类可用于需求细分。

| 方法 | 根据什么分 | 适合探索 |
|---|---|---|
| K-Means | 离哪个中心最近，以欧氏距离平方度量簇内误差 | 数值空间中紧凑、较分开的簇 |
| 层次聚类 | 逐步合并近似的簇，切树得到不同粒度 | 想看数据的分组层级 |
| DBSCAN | 密度可达，稀疏点可能被判为噪声 | 弯曲形状和噪声，密度差异大时需谨慎 |
| 谱聚类 | 先建相似图，再在图的低维表示中分组 | 非凸形状，计算和相似图参数需要评估 |

### 11. 手推 K-Means 的每一轮

给 6 个一维点 [1,2,3,8,9,10]，K=2，故意把初始中心选为 1 和 3，距离相等时本例优先分给左簇。

| 轮次 | 用旧中心分配 | 求均值得到新中心 |
|---|---|---|
| 1（中心 1、3） | [1,2] 与 [3,8,9,10] | 1.5、7.5 |
| 2（中心 1.5、7.5） | [1,2,3] 与 [8,9,10] | 2、9 |
| 3（中心 2、9） | 组别和上一轮一样 | 2、9，收敛 |

目标 SSE 是所有点到自己中心的距离平方之和。最终 SSE=(1+0+1)+(1+0+1)=4。固定中心时把点交给最近中心可降低或保持 SSE；固定分组时，均值让簇内平方误差最小。均值可位于两个真实样本之间。实践中可因中心移动低于容差或达到迭代上限而停止，结果可能是局部最优。

`init="k-means++"` 让初始中心更有机会拉开距离，`n_init` 决定从多少次初始化结果中选更低 SSE 的一次。异常值会拉动均值；特征跨度过大可能决定距离；月牙形或大小差异悬殊的簇也较难处理。先审视特征、异常值和簇形状，再比较算法。降维侧重压缩表示，可在聚类前试用；业务是否还能解释新维度也要考虑。

### 12. 选择 K：SSE、轮廓系数和 CH

| 指标 | 计算思想 | 怎样用 |
|---|---|---|
| SSE / `inertia_` | 簇内距离平方和 | 同一数据与表示上，理论最优 SSE 随 K 增大不会上升。肘部法找收益明显变缓的位置，作为候选 |
| 轮廓系数 SC | a 为到本簇其他点的平均距离，b 为到最近其他簇的平均距离，s=(b−a)/max(a,b)，全局取平均 | 范围 −1 至 1，接近 1 表示簇内紧、簇间远，负值提示可能分错；如 a=2、b=6，则 s≈0.667 |
| Calinski–Harabasz 指数 CH | (簇间离散量/(K−1)) ÷ (簇内离散量/(n−K)) | 衡量分离相对于紧实的程度，同一数据通常越大越好 |

SC、CH 都需要实际簇数满足 2 到样本数减 1。比较时固定数据、特征和缩放口径；若指标意见不同，检查簇规模、重抽样稳定性、时间稳定性以及每组能否对应清楚的业务动作。没有人工参考标签时，直接用簇编号算分类准确率没有意义；若有模拟真实簇标签，可以用对编号置换不敏感的 ARI 对照，例如下面的实验。

```python
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import adjusted_rand_score, silhouette_score

X, reference = make_blobs(n_samples=300, centers=4, cluster_std=0.65, random_state=42)
for k in [2, 3, 4, 5]:
    model = KMeans(n_clusters=k, n_init=10, random_state=42)
    labels = model.fit_predict(X)
    print(k, round(model.inertia_, 1), round(silhouette_score(X, labels), 3),
          round(adjusted_rand_score(reference, labels), 3))
```

`fit(X)` 学中心，`fit_predict(X)` 同时返回训练点簇号，`predict(new_X)` 给新点分配最近的已拟合中心，`transform(new_X)` 给出到每个中心的距离。读 `cluster_centers_`、`labels_`、`inertia_` 和 `n_iter_` 可分别看中心、训练点簇号、SSE 和迭代轮数。

### 13. 实训：用课程客户数据分群

先选收入和消费评分两列，便于将结果画成散点图与中心。示例沿用这两列的原尺度以便对照课程。下一轮可以标准化后重新做完整比较，观察两个字段的重要程度和群体变化。若加入名义类别，独热编码会改变距离结构；先确认编码后的类别参与分群是否有业务意义。客户 ID 用于回连结果。

```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import calinski_harabasz_score, silhouette_score

data = pd.read_csv(r"D:\heima\wodke\day4\03-代码\day04\data\customers.csv")
cols = ["Annual Income (k$)", "Spending Score (1-100)"]
X = data[cols]
models = {}
print("K / SSE / SC / CH")
for k in range(1, 9):
    model = KMeans(n_clusters=k, init="k-means++", n_init=20, random_state=42)
    labels = model.fit_predict(X)
    models[k] = model
    sc = round(silhouette_score(X, labels), 3) if k > 1 else "-"
    ch = round(calinski_harabasz_score(X, labels), 1) if k > 1 else "-"
    print(k, round(model.inertia_, 1), sc, ch)

model = models[5]  # 课程案例候选，先读指标，再核对画像
profile = X.assign(cluster=model.labels_).groupby("cluster").agg(
    size=(cols[0], "size"),
    mean_income=(cols[0], "mean"),
    mean_spending_score=(cols[1], "mean"),
)
print(profile.round(1).sort_values("mean_income"))
new_customer = pd.DataFrame([[80, 75]], columns=cols)
print("新客户簇号:", model.predict(new_customer)[0])
```

本次实跑中，K=5 的轮廓系数约为 0.554，是搜索范围内最高值，CH 则在 K=8 时更高。K=5 是便于解释的业务候选，可以先检查五个群体是否都值得采取不同动作。

读表先看哪个簇平均收入高、消费评分也高，再看人数是否足够。可以将这种群组当作会员权益实验的候选；高收入低评分可先调查触达率和需求，用留出对照组估计活动增量。消费评分无法直接替代未来购买概率或利润。上线可按月计算固定时间窗的行为指标，用训练时的预处理与旧中心做批分配；重训时按画像比较新旧簇、避免用编号硬匹配，并监控小簇、流失和异常距离。

## 复述与自测

1. **回归**：误差为 −3 和 1 时，MAE、MSE、RMSE 分别是多少？  
   答：2、5、√5。若大额错误特别贵，补看 RMSE 和高损失样本。
2. **梯度**：当前参数为 2、梯度为 3、学习率为 0.1，更新成多少？  
   答：1.7。若学习率加倍，可手算下一步并比较损失。
3. **树**：为什么切分后不纯度要按左右人数加权？  
   答：左右两边代表的样本数量不同，一片很纯却很小的叶子不应支配结果。
4. **森林**：把树从 150 改为 300，应该看什么？  
   答：同一训练内切分上的 macro F1、波动、耗时和部署体积。OOB 作为补充。
5. **聚类**：K 从 5 改为 8，SSE 更低就采用 8 吗？  
   答：还要核对 SC、CH、各簇大小、稳定性与可执行性。对同一批数据画散点和质心有助于理解。
6. **工程作业**：房价案例输出训练与验证残差；单树案例比较不同深度和叶子数；客户案例将原尺度与标准化的画像并排比较。每个项目写一条“如果上线，我会监控什么”。

## 下一步学深度学习，哪些知识能直接复用？

线性回归的 Xw+b 就是神经网络线性层的基本计算；多层网络将线性层与非线性激活组合。MSE 和梯度下降对应“前向预测 → 算损失 → 反向传播 → 优化器更新”。树模型是表格任务的常用对照组，聚类则能用来探索神经网络产生的向量表示。建议用同一份手写数字数据练习 KNN、简单多层感知机和 CNN，保持切分及评估口径一致，再解释哪类图片仍然容易混淆。

## 来源索引

- `D:\heima\wodke\day2\02-笔记\线性回归算法\线性回归.md`
- `D:\heima\wodke\day3\02-笔记\决策树\决策树.md`
- `D:\heima\wodke\day3\02-笔记\集成学习\集成学习.md`
- `D:\heima\wodke\day4\02-笔记\聚类.md`

