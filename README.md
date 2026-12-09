# Steam 游戏评论舆情采集与分析

独立完成的一条游戏评论舆情分析流水线：采集 Steam 公开接口评论 → 清洗 → DeepSeek 大模型批量打情绪与话题标签 → Matplotlib 可视化。

## 项目流程

1. **采集** `fetch_steam.py`：调用 Steam 公开接口采集《赛博朋克 2077》英文评论，实现失败重试与断点续跑，共采集 2000 条。
2. **清洗** `clean.py`：Pandas 去空、去重、时间标准化，清洗后保留有效评论 1583 条。
3. **打标** `analyze.py`：调用 DeepSeek API，每批 20 条批量完成情绪分类（正面/中性/负面）与 8 类观点话题标注。
4. **可视化** `visualize.py`：输出情绪占比饼图与差评话题条形图。

## 分析结果（1583 条）

- 正面 1229（77.6%）、中性 186（11.7%）、负面 168（10.6%）
- 负面话题分布：BUG 与崩溃 50、玩法体验 48、剧情故事 36、其他 20、优化性能 8

## 分析结果（1583 条）

- 正面 1229（77.6%）、中性 186（11.7%）、负面 168（10.6%）
- 负面话题分布：BUG 与崩溃 50、玩法体验 48、剧情故事 36、其他 20、优化性能 8

## 技术栈

Python、requests、Pandas、DeepSeek API、Matplotlib

## 运行说明

1. 安装依赖：`pip install requests pandas matplotlib openai`
2. 在 `analyze.py` 中填入自己的 DeepSeek API Key
3. 依次运行：`python fetch_steam.py` → `python clean.py` → `python analyze.py` → `python visualize.py`
