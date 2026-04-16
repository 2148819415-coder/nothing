import pandas as pd

# 创建DataFrame（多列数据）
data = {
    "姓名": ["张三", "李四", "王五"],
    "年龄": [20, 21, 22],
    "成绩": [90, 85, 95]
}
df = pd.DataFrame(data)
print(df)