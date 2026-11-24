# 需求: 绘制中美日三个国家的GDP数据每年变化折线图
# 1.导包
import pandas as pd
import matplotlib.pyplot as plt
# 注意:新版本需要指定 matplotlib 使用 TkAgg 作为图形后端来渲染和显示图表
import matplotlib
matplotlib.use('TkAgg')
# 注意:中文显示需要额外设置字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 2.读取数据
df = pd.read_csv("1960-2019全球GDP数据.csv", sep=',', encoding='gbk')
# 3.了解数据
print(df.shape)
# 4.数据预处理
# 因为数据中有很多列数据是空的NaN,所以需要删除空值
df.dropna(inplace=True)
print(df.shape)
# 5.数据分析
# 步骤1: 获取中美日的gdp数据
df_cn = df[df["country"] == "中国"].copy()
df_us = df[df["country"] == "美国"].copy()
df_jp = df[df["country"] == "日本"].copy()
# 步骤2: 使用年份作为索引列
df_cn.set_index("year", inplace=True)
df_us.set_index("year", inplace=True)
df_jp.set_index("year", inplace=True)
# 步骤3: 把GDP列名分别改为中国,美国,日本,方便区分
df_cn.rename(columns={"GDP": "中国"}, inplace=True)
df_us.rename(columns={"GDP": "美国"}, inplace=True)
df_jp.rename(columns={"GDP": "日本"}, inplace=True)
# 6.数据可视化
plt.title("1960-2019年中美日GDP数据折线图")
plt.plot(df_cn.index, df_cn["中国"], label="中国", color="red")
plt.plot(df_us.index, df_us["美国"], label="美国", color="green")
plt.plot(df_jp.index, df_jp["日本"], label="日本", color="blue")
# 添加图例和网格
plt.legend()
plt.grid()
# 展示
plt.show()