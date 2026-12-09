# Steam 游戏评论舆情采集与分析 (Steam Game Review Sentiment Analysis)

基于 Python 调用 Steam 公开接口采集《赛博朋克 2077》英文评论，经清洗、DeepSeek 大模型批量打标，完成情绪分类与观点话题标注，并输出可视化结果，形成一条完整的评论舆情分析流水线。

## 🛠 技术栈
- **采集**：Python, requests
- **数据处理**：Pandas
- **大模型**：DeepSeek API（OpenAI 兼容）
- **可视化**：Matplotlib

## ✨ 核心功能
- **采集与容错**：调用 Steam 公开接口采集英文评论 2000 条，实现失败重试与断点续跑，避免网络超时导致中断重抓。
- **清洗与标准化**：Pandas 去空、去重、时间戳转标准日期，清洗后保留有效评论 1583 条。
- **大模型打标**：调用 DeepSeek API 每批 20 条批量完成情绪分类（正面/中性/负面）与 8 类观点话题标注（剧情、玩法、BUG、优化等）。
- **结果与可视化**：输出情绪占比饼图与差评话题条形图，正面占 77.6%；负面集中于 BUG 崩溃（50）、玩法体验（48）、剧情故事（36），可直接定位产品优先优化方向。

## 📊 分析结果（1583 条）
- **情绪占比**：正面 1229（77.6%）、中性 186（11.7%）、负面 168（10.6%）
- **负面话题分布**：BUG 与崩溃 50、玩法体验 48、剧情故事 36、其他 20、优化性能 8，其余为价格性价比、画面美术等零散反馈
<img width="1622" height="972" alt="屏幕截图 2026-12-09 155721" src="https://github.com/user-attachments/assets/049f3c0b-50fe-4817-8105-b8bd9a2b34c0" />
<img width="1556" height="816" alt="屏幕截图 2026-12-09 155744" src="https://github.com/user-attachments/assets/924a00c1-4d8d-4d80-9adb-03a745fa1021" />


## 🚀 如何运行
1. 安装依赖：`pip install requests pandas matplotlib openai`
2. 在 `analyze.py` 中填入自己的 DeepSeek API Key。
3. 依次运行：`python fetch_steam.py` → `python clean.py` → `python analyze.py` → `python visualize.py`

## 👨‍💻 作者
**李红枫**
- 邮箱：[1928971092@qq.com]
- 求职意向：数据开发实习生
