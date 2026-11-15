#!/usr/bin/env python3
"""
aidata —— AI 数据智库 公开数据 API 的零依赖命令行客户端(仅用 Python 标准库)。
================================================================================
供任意 Agent / 人类直接取数,无需安装第三方包、无需 API Key。

基址(按优先级):--base 参数  >  环境变量 AIDATA_API_BASE  >  默认云端。

用法:
    python aidata.py list [--source ramp] [--category models]   # 数据集目录
    python aidata.py sources                                     # 数据来源与许可
    python aidata.py meta <dataset-id>                           # 某数据集:字段/样例/行数
    python aidata.py get  <dataset-id> [--limit N] [--offset N] [--csv]
    python aidata.py get  ramp-adoption --limit 100              # 取数据(JSON,默认全量)
    python aidata.py get  wsts-billings --csv > wsts.csv         # 导出 CSV

示例数据集 id:aa-models(能力榜)、epoch-models、epoch-hardware、ornn-compute-cost、
    wsts-billings、mem-prices、ramp-adoption、ramp-spend-breakdown、ramp-model-breakdown …
    先跑 `list` 看全部。
"""

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

# 强制 UTF-8 输出:Windows 控制台默认 cp936/gbk,遇到 © 等字符会报错。
for _stream in ("stdout", "stderr"):
    try:
        getattr(sys, _stream).reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

DEFAULT_BASE = "https://aidata-api.jrglobal.xyz"


def _base(args) -> str:
    return (getattr(args, "base", None) or os.getenv("AIDATA_API_BASE") or DEFAULT_BASE).rstrip("/")


def _fetch(url: str, as_text: bool = False):
    req = urllib.request.Request(url, headers={"User-Agent": "aidata-cli/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode("utf-8")
    return raw if as_text else json.loads(raw)


def _print_json(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def cmd_list(args):
    q = {}
    if args.source:
        q["source"] = args.source
    if args.category:
        q["category"] = args.category
    url = f"{_base(args)}/v1/datasets"
    if q:
        url += "?" + urllib.parse.urlencode(q)
    data = _fetch(url)
    items = data.get("data", data if isinstance(data, list) else [])
    print(f"# {len(items)} datasets  (base: {_base(args)})\n")
    for d in items:
        src = (d.get("source") or {})
        src_name = src.get("name") if isinstance(src, dict) else src
        print(f"  {d['id']:<32} {d.get('title','')}")
        print(f"  {'':<32} 来源:{src_name} · 单位:{d.get('unit','')} · 更新:{d.get('update_freq','')}")
    print("\n取数:python aidata.py get <id> [--limit N] [--csv]")


def cmd_sources(args):
    data = _fetch(f"{_base(args)}/v1/sources")
    for s in data.get("data", []):
        print(f"  {s['id']:<18} {s.get('name','')}  [{s.get('license','')}]")
        print(f"  {'':<18} {s.get('url','')}")
        print(f"  {'':<18} datasets: {', '.join(s.get('datasets', []))}\n")


def cmd_meta(args):
    _print_json(_fetch(f"{_base(args)}/v1/datasets/{args.dataset_id}"))


def cmd_get(args):
    q = {}
    if args.limit:
        q["limit"] = args.limit
    if args.offset:
        q["offset"] = args.offset
    if args.csv:
        q["format"] = "csv"
    url = f"{_base(args)}/v1/datasets/{args.dataset_id}/data"
    if q:
        url += "?" + urllib.parse.urlencode(q)
    if args.csv:
        sys.stdout.write(_fetch(url, as_text=True))
    else:
        _print_json(_fetch(url))


def main():
    p = argparse.ArgumentParser(
        prog="aidata", description="AI 数据智库 公开数据 API 客户端(零依赖)")
    p.add_argument("--base", help="API 基址(默认 $AIDATA_API_BASE 或云端)")
    sub = p.add_subparsers(dest="cmd", required=True)

    pl = sub.add_parser("list", help="列出数据集目录")
    pl.add_argument("--source"); pl.add_argument("--category")
    pl.set_defaults(func=cmd_list)

    ps = sub.add_parser("sources", help="列出数据来源与许可")
    ps.set_defaults(func=cmd_sources)

    pm = sub.add_parser("meta", help="某数据集元信息(字段/样例/行数)")
    pm.add_argument("dataset_id")
    pm.set_defaults(func=cmd_meta)

    pg = sub.add_parser("get", help="取某数据集的数据")
    pg.add_argument("dataset_id")
    pg.add_argument("--limit", type=int, default=0)
    pg.add_argument("--offset", type=int, default=0)
    pg.add_argument("--csv", action="store_true", help="输出 CSV(默认 JSON)")
    pg.set_defaults(func=cmd_get)

    args = p.parse_args()
    try:
        args.func(args)
    except urllib.error.HTTPError as e:
        print(f"[HTTP {e.code}] {e.reason} — {args.__dict__.get('dataset_id','')}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"[错误] {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
