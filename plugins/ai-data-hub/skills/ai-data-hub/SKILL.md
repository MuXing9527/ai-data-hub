---
name: ai-data-hub
description: Fetch real numeric AI-industry datasets from the AI 数据智库 (AI Data Hub) free public REST API — frontier models (training compute, parameters), ML hardware & AI chips, data centers, model capability/price/speed benchmarks, GPU compute-cost index, DRAM/NAND/HBM memory prices, global semiconductor billings, big-tech capex, OpenRouter usage, and US business AI adoption & spending (Ramp AI Index). Use whenever you need factual, up-to-date numbers or time series about AI models, hardware, compute cost, semiconductor market, or enterprise AI adoption/spend to answer a question, build a chart, or run analysis. Sources include Epoch AI, Artificial Analysis, WSTS, Ramp, Stanford DAM, SEC, OpenRouter. No API key required.
---

# AI 数据智库 · AI Data Hub — data access

A free, versioned, read-only REST API aggregating ~30 curated AI-industry datasets
from authoritative sources. **No API key. No auth.** Just call it.

- **Base URL:** `https://aidata-api.jrglobal.xyz` (override with env `AIDATA_API_BASE`)
- **Interactive docs (OpenAPI/Swagger):** `<base>/docs` · **Human docs:** `<base(:8080)>/developers`

## Fastest path — the bundled CLI (zero dependencies, stdlib only)

```bash
python skills/ai-data-hub/scripts/aidata.py list                 # dataset catalog
python skills/ai-data-hub/scripts/aidata.py sources              # sources + licenses
python skills/ai-data-hub/scripts/aidata.py meta ramp-adoption   # fields + sample + row count
python skills/ai-data-hub/scripts/aidata.py get ramp-adoption --limit 100
python skills/ai-data-hub/scripts/aidata.py get wsts-billings --csv > wsts.csv
```
(The script path is relative to this skill folder; adjust if your CWD differs. It reads
`AIDATA_API_BASE` if set.)

## Or call the API directly (curl / any HTTP client)

| Method & path | What |
|---|---|
| `GET /v1` | API overview: version, counts, links |
| `GET /v1/sources` | data sources: name / url / license / datasets |
| `GET /v1/datasets` | dataset catalog (filter `?source=` / `?category=`) |
| `GET /v1/datasets/{id}` | one dataset: metadata + `fields` + `sample` + `row_count` |
| `GET /v1/datasets/{id}/data` | the rows; params: `limit`, `offset`, `format=json\|csv` |

```bash
curl https://aidata-api.jrglobal.xyz/v1/datasets
curl "https://aidata-api.jrglobal.xyz/v1/datasets/aa-models/data?limit=50"
curl "https://aidata-api.jrglobal.xyz/v1/datasets/ramp-model-breakdown/data?format=csv"
```

JSON data responses are enveloped:
```json
{ "object": "dataset_data", "dataset": "ramp-adoption",
  "source": "Ramp Economics Lab", "license": "© Ramp Business Corporation",
  "total": 2798, "count": 100, "offset": 0, "next_offset": 100, "data": [ ... ] }
```
Paginate with `offset`/`next_offset`. `limit=0` (default) returns all rows.

## Dataset catalog (ids)

- **Models & capability:** `aa-models`, `epoch-models`, `epoch-training-compute`,
  `openrouter-benchmarks`, `openrouter-speed`
- **Hardware · chips · data centers:** `epoch-hardware`, `epoch-chip-sales`,
  `epoch-chip-owners`, `epoch-chip-components`, `epoch-data-centers`, `mem-prices`
- **Compute cost · market:** `ornn-compute-cost`, `wsts-billings`
- **Companies · society · security:** `epoch-companies`, `epoch-companies-timeseries`,
  `sec-capex`, `epoch-polling`, `epoch-cyber-vulnerabilities`
- **Usage (OpenRouter):** `openrouter-usage`, `openrouter-task`, `openrouter-apps`
- **Enterprise AI adoption & spend (Ramp AI Index, real transactions not surveys):**
  `ramp-adoption`, `ramp-adoption-state`, `ramp-adoption-us-estimate`,
  `ramp-spend-breakdown`, `ramp-model-breakdown`, `ramp-spend-per-employee`,
  `ramp-model-share-curated`, `ramp-spend-share-curated`, `ramp-spend-per-employee-curated`

Always run `list` (or `GET /v1/datasets`) first to see the current set, then `meta <id>`
to learn the exact fields before fetching.

## Attribution & terms (important)

Each dataset carries its own source and license (returned in every response and in
`/v1/sources`): e.g. Epoch AI is CC BY 4.0; WSTS, Ramp, Artificial Analysis are
© their owners (research-use citation). **When you present or redistribute this data,
attribute the original source and respect its license.** The API is a research-use
aggregator, provided free and best-effort with no uptime guarantee.
