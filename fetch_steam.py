import json, time, requests, pandas as pd

API = "https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/"
APP_ID = 1091500          
NUM_PER_PAGE = 100
MAX_PAGES = 20

def get_one_page(payload, retry=5):
    for attempt in range(retry):
        try:
            r = requests.get(
                API,
                params={"input_json": json.dumps(payload)},
                timeout=(10, 60),          
                headers={"User-Agent": "Mozilla/5.0"},
            )
            r.raise_for_status()
            return r.json().get("response", {})
        except Exception as e:
            print(f"第 {attempt+1} 次请求失败：{e}，等5秒重试")
            time.sleep(5)
    return None

def fetch_reviews(app_id):
    cursor = "*"
    rows = []
    for page in range(MAX_PAGES):
        payload = {
            "appid": app_id,
            "filter": 2,
            "languages": ["english"],
            "purchase_type": 1,
            "num_per_page": NUM_PER_PAGE,
            "cursor": cursor,
            "filter_offtopic_activity": False,
        }
        body = get_one_page(payload)
        if body is None:
            print("连续重试仍失败，停止抓取，保留已抓到的数据")
            break
        batch = body.get("reviews", [])
        if not batch:
            break
        for rev in batch:
            rows.append({
                "review_id": rev.get("recommendationid"),
                "voted_up": rev.get("voted_up"),
                "language": rev.get("language"),
                "playtime_hours": rev.get("author", {}).get("playtime_forever", 0) / 60,
                "created": rev.get("timestamp_created"),
                "updated": rev.get("timestamp_updated"),
                "votes_up": rev.get("votes_up"),
                "votes_funny": rev.get("votes_funny"),
                "review": (rev.get("review") or "").strip(),
            })
        nxt = body.get("cursor")
        if not nxt or nxt == cursor or len(batch) < NUM_PER_PAGE:
            break
        cursor = nxt
        print(f"第 {page+1} 页完成，累计 {len(rows)} 条")
        time.sleep(2)
    return rows

if __name__ == "__main__":
    data = fetch_reviews(APP_ID)
    df = pd.DataFrame(data)
    if len(df) == 0:
        print("一条都没抓到，说明直连 Steam 不通，需要换源")
    else:
        df.to_csv("reviews_raw.csv", index=False, encoding="utf-8-sig")
        print(f"抓取完成，共 {len(df)} 条，已存 reviews_raw.csv")