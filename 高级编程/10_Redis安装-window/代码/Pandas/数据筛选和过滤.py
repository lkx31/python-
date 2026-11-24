import pandas as pd
import numpy as np

# 创建示例数据
df = pd.DataFrame({
    '姓名': ['张三', '李四', '王五', '赵六', '钱七'],
    '年龄': [25, 30, 35, 28, 32],
    '部门': ['技术部', '销售部', '技术部', '人事部', '销售部'],
    '工资': [5000, 7000, 6000, 5500, 7500]
})
#条件筛选年龄大于30岁的

print(df.loc[df["年龄"]>30])
#技术部的员工

print(df.loc[df["部门"]=="技术部"])
#技术部和销售部的员工

print(df.loc[df["部门"].isin(["技术部","销售部"])])
print("****"*20)
#用query

print(df.query('年龄>30 and 工资<7000'))
print("****"*20)
#工资降序
print(df.sort_values(by="工资",ascending=False))
print("****"*20)
#按多列排序（部门升序，工资降序
print(df.sort_values(by=["部门","工资"],ascending=[True,False]))