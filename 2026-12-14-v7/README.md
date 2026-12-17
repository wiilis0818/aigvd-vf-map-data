# VF-Map · V7 · EXP-001

[完整复现包](../EXP001_Code_Review.zip) 包含历史请求、查询参数、原始 JSON、关键词工作簿与校验程序。ZIP SHA-256 为 `e629cb1086d36b26848d8487c16fd9e3fe3c372d87f16396387731f13f4cfb88`。

[关键词组](./inputs/groups.json) · [模块及并集请求](./queries.txt) · [并集 URL](./union_url.txt) · [试查程序](./code/EXP001_Exact_Pilot.py) · [并集程序](./code/EXP001_Union_Overlap.py)

```text
AI AND (((A OR B OR C) AND G) OR (D AND L) OR (E AND G2))
```

2026-12-14 多伦多时间 22:48 起的五个模块累计 53,269 次命中，23:21 的并集查询返回 44,192 个 Works。解压复现包后查看 union/ABCDE.json 的 meta.count，或在解压后的 EXP001_Code_Review 目录执行 python verify.py。两个历史脚本均内嵌查询条件，修改词表不会自动改变请求。直接运行它们会发送在线查询。
