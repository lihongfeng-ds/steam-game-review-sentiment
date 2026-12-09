import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import font_manager

# 中文字体
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv("result.csv")
df["date"] = pd.to_datetime(df["date"])

# 图1：情绪占比
plt.figure(figsize=(6, 6))
vc = df["emotion"].value_counts()
plt.pie(vc.values, labels=vc.index, autopct="%1.1f%%", startangle=90)
plt.title("玩家评论情绪分布")
plt.savefig("sentiment.png", dpi=150, bbox_inches="tight")
plt.close()

# 图2：差评话题分布（只看负面）
neg = df[df["emotion"] == "负面"]
plt.figure(figsize=(8, 5))
tc = neg["topic"].value_counts()
plt.barh(tc.index[::-1], tc.values[::-1])
plt.title("差评主要吐槽点（负面评论话题分布）")
plt.xlabel("评论数")
plt.tight_layout()
plt.savefig("topic.png", dpi=150, bbox_inches="tight")
plt.close()

# 图3：情绪随时间趋势（按月）
df["month"] = df["date"].dt.to_period("M").astype(str)
pivot = df.groupby(["month", "emotion"]).size().unstack(fill_value=0)
plt.figure(figsize=(10, 5))
for col in ["正面", "负面", "中性"]:
    if col in pivot:
        plt.plot(pivot.index, pivot[col], marker="o", label=col)
plt.title("评论情绪月度趋势")
plt.xlabel("月份")
plt.ylabel("评论数")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("trend.png", dpi=150, bbox_inches="tight")
plt.close()

# 打印关键结论，方便写报告
print("=== 情绪占比 ===")
print(df["emotion"].value_counts())
print("\n=== 负面评论话题 TOP ===")
print(neg["topic"].value_counts().head(5))
print("\n三张图已生成：sentiment.png / topic.png / trend.png")