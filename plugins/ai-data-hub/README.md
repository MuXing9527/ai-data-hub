# ai-data-hub — AI 数据智库数据获取 Skill / Plugin

让任意 **Claude Code / AI Agent / 人** 直接、免费获取本站聚合的 ~30 个 AI 行业数据集
(前沿模型、硬件、芯片、算力成本、内存/半导体行情、企业 AI 采用与支出等)。

- 底层是一套公开只读 REST API:`https://aidata-api.jrglobal.xyz/v1`(**无需 API Key**)。
- 交互式文档:`https://aidata-api.jrglobal.xyz/docs` · 网页文档:`https://aidata.jrglobal.xyz/developers`

---

## 安装方式(任选其一)

### 1) 作为 Claude Code 插件安装(推荐,可分享)

前提:本仓库对安装者可访问(公开仓库,或已授权的私有仓库)。

```
/plugin marketplace add MuXing9527/ai-data
/plugin install ai-data-hub@ai-data-hub
```

安装后,当对话涉及「AI 模型/硬件/算力成本/半导体/企业 AI 采用」等真实数据时,
Agent 会自动用上本 skill(也可显式 `/ai-data-hub`)。

### 2) 手动放入 skills 目录(不装插件也能用)

把 `plugins/ai-data-hub/skills/ai-data-hub/` 整个文件夹复制到:

- 个人级(所有项目可用):`~/.claude/skills/ai-data-hub/`
- 项目级(仅该项目):`<项目>/.claude/skills/ai-data-hub/`

### 3) 完全不装,直接调 API

任何 Agent / 脚本 / curl 都能直接打:

```bash
curl https://aidata-api.jrglobal.xyz/v1/datasets
curl "https://aidata-api.jrglobal.xyz/v1/datasets/ramp-adoption/data?limit=100"
```

---

## 用法速览

自带零依赖 CLI(仅用 Python 标准库,无需 pip 安装任何东西):

```bash
python skills/ai-data-hub/scripts/aidata.py list                 # 数据集目录
python skills/ai-data-hub/scripts/aidata.py sources              # 来源与许可
python skills/ai-data-hub/scripts/aidata.py meta ramp-adoption   # 字段/样例/行数
python skills/ai-data-hub/scripts/aidata.py get  ramp-adoption --limit 100
python skills/ai-data-hub/scripts/aidata.py get  wsts-billings --csv > wsts.csv
```

自定义 API 基址(如日后换域名):设环境变量 `AIDATA_API_BASE=https://api.example.com`,
或加 `--base` 参数。

---

## 数据来源与许可

各数据集来源与许可不同(Epoch AI 为 CC BY 4.0;WSTS、Ramp、Artificial Analysis 等为各自版权),
每次响应与 `/v1/sources` 均已标注。**引用/再分发时请署名原始来源并遵守其条款。**
本 API 为研究性聚合,免费、尽力而为,不保证可用性。
