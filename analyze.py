import time, json, pandas as pd
from openai import OpenAI

API_KEY = "在这里填你的key"     
client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com")
MODEL = "deepseek-flash"

BATCH = 20          # 每批发20条一起分析
TOPICS = ["剧情故事","优化性能","画面美术","玩法体验","价格性价比","BUG与崩溃","音乐配音","其他"]

sys_prompt = (
    "你是游戏舆情分析助手。给你一批玩家游戏评论，每条带编号。"
    "对每条只输出一个JSON数组，每个元素格式："
    '{"id":编号,"emotion":"正面/负面/中性","topic":"分类","reason":"一句话理由"}。'
    f'topic只能从这些里选：{"/".join(TOPICS)}。reason用中文，不超过20字。'
    "只输出JSON数组，不要任何多余文字。"
)

def analyze_batch(items, retry=3):
    text = "\n".join(f"[{i}] {r}" for i, r in items)
    for attempt in range(retry):
        try:
            resp = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": sys_prompt},
                    {"role": "user", "content": text},
                ],
                temperature=0.1,
            )
            content = resp.choices[0].message.content.strip()
            content = content[content.find("["):content.rfind("]")+1]   # 去掉可能的多余包装
            return json.loads(content)
        except Exception as e:
            print(f"  批次失败第{attempt+1}次：{e}，等3秒重试")
            time.sleep(3)
    return []

def main():
    df = pd.read_csv("reviews_clean.csv")
    out_path = "result.csv"
    done = {}
    try:
        old = pd.read_csv(out_path)
        done = {r: i for r, i in zip(old["review_id"], old["emotion"])}
    except FileNotFoundError:
        old = None

    results = [] if old is None else old.to_dict("records")
    todo = [r for r in df.itertuples() if r.review_id not in done]
    print(f"待分析：{len(todo)} 条")

    for start in range(0, len(todo), BATCH):
        chunk = todo[start:start+BATCH]
        items = [(i, row.review) for i, row in enumerate(chunk)]
        # 用局部编号映射回真实行
        labels = analyze_batch(items)
        label_map = {int(x["id"]): x for x in labels}
        for i, row in enumerate(chunk):
            x = label_map.get(i, {})
            results.append({
                "review_id": row.review_id,
                "sentiment_label": row.sentiment_label,
                "playtime_hours": row.playtime_hours,
                "play_bucket": row.play_bucket,
                "date": row.date,
                "emotion": x.get("emotion", "未知"),
                "topic": x.get("topic", "其他"),
                "reason": x.get("reason", ""),
                "review": row.review,
            })
        pd.DataFrame(results).to_csv(out_path, index=False, encoding="utf-8-sig")
        print(f"已处理 {len(results)}/{len(df)}")
        time.sleep(1)

    print("全部完成，结果在 result.csv")

if __name__ == "__main__":
    main()