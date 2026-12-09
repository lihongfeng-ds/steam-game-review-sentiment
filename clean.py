import pandas as pd

df = pd.read_csv("reviews_raw.csv")
print("原始条数：", len(df))

# 1. 去掉空评论、重复评论
df = df[df["review"].notna()]
df["review"] = df["review"].astype(str).str.strip()
df = df[df["review"].str.len() > 10]          # 太短的没分析价值
df = df.drop_duplicates(subset=["review_id"])

# 2. 时间戳转成可读日期
df["created"] = pd.to_datetime(df["created"], unit="s", errors="coerce")
df["date"] = df["created"].dt.date

# 3. 好评/差评转中文标签
df["sentiment_label"] = df["voted_up"].map({True: "好评", False: "差评"})

# 4. 游玩时长分桶（0-2h 轻度，2-10h 中度，10h+ 深度）
def play_bucket(h):
    if h < 2: return "0-2h"
    if h < 10: return "2-10h"
    return "10h+"
df["play_bucket"] = df["playtime_hours"].apply(play_bucket)

# 5. 只保留要用的列，输出干净表
keep = ["review_id", "sentiment_label", "playtime_hours", "play_bucket",
        "date", "votes_up", "votes_funny", "review"]
df = df[keep].reset_index(drop=True)

df.to_csv("reviews_clean.csv", index=False, encoding="utf-8-sig")
print("清洗后条数：", len(df))
print(df["sentiment_label"].value_counts())