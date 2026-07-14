# AI 数据智库 · AI Data Hub — Claude Code Plugin

让 **Claude Code / AI Agent / 人** 免费获取 AI 行业真实数据(前沿模型、硬件、芯片、算力成本、
内存/半导体行情、企业 AI 采用与支出等 ~30 个数据集),底层是一套公开只读 REST API,**无需 API Key**。

数据来源:Epoch AI、Artificial Analysis、WSTS、Ramp、Stanford DAM、SEC、OpenRouter。

> 本仓库仅含**插件**(不含数据站源码)。API 基址:`http://106.54.53.147:8000`。

---

## 安装(Claude Code 插件)

```
/plugin marketplace add MuXing9527/ai-data-hub
/plugin install ai-data-hub@ai-data-hub
```

装好后,凡对话涉及「AI 模型/硬件/算力成本/半导体/企业 AI 采用」等真实数据,Agent 会自动用它取数。

## 不用 Claude Code?直接调 API

```bash
curl http://106.54.53.147:8000/v1/datasets                         # 数据集目录
curl "http://106.54.53.147:8000/v1/datasets/ramp-adoption/data?limit=100"
curl "http://106.54.53.147:8000/v1/datasets/wsts-billings/data?format=csv" -o wsts.csv
```

或用自带的零依赖 CLI(仅 Python 标准库):

```bash
python plugins/ai-data-hub/skills/ai-data-hub/scripts/aidata.py list
python plugins/ai-data-hub/skills/ai-data-hub/scripts/aidata.py get ramp-adoption --limit 100
```

交互式文档:`http://106.54.53.147:8000/docs` · 网页文档:`http://106.54.53.147:8080/developers`

## 接口

| 方法 & 路径 | 说明 |
|---|---|
| `GET /v1/datasets` | 数据集目录(`?source=` / `?category=` 过滤) |
| `GET /v1/datasets/{id}` | 单个数据集:元信息 + 字段 + 样例 + 行数 |
| `GET /v1/datasets/{id}/data` | 数据行;`limit` / `offset` / `format=json\|csv` |
| `GET /v1/sources` | 数据来源与许可 |

## 署名与许可

各数据集来源与许可不同(Epoch AI 为 CC BY 4.0;WSTS、Ramp、Artificial Analysis 等为各自版权),
每次响应与 `/v1/sources` 均已标注。**引用/再分发时请署名原始来源并遵守其条款。**
本 API 为研究性聚合,免费、尽力而为,不保证可用性。
