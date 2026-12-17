# AIGVD · VF-Map

## EXP-001 · V7 OpenAlex 检索复核

2026-12-14 的五个模块累计命中 53,269 次。OpenAlex 对五式并集返回 44,192 个 Works。该数字来自 API 的 `meta.count`，尚未完成全量下载、版本合并或人工筛选。

下载 [EXP001_Code_Review.zip](./EXP001_Code_Review.zip) 并解压，在 EXP001_Code_Review 目录阅读 `README_先读.txt`。

- 离线核验：`python verify.py`
- 复查原始响应：`union/ABCDE.json`
- 重跑并集：`python verify.py --union`（会使用 OpenAlex 查询额度，数据库更新可能导致数量变化）

ZIP SHA-256 `e629cb1086d36b26848d8487c16fd9e3fe3c372d87f16396387731f13f4cfb88`
