#!/usr/bin/env python3
"""Render the findings report (review candidates) from data/findings/findings.json.

Outputs:
  report/FINDINGS.md      human-readable candidate list (繁中 headings + EN quotes)
  data/reports/summary.json
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FINDINGS, REPORT_DIR, REPORTS, now_iso, read_json, write_json  # noqa: E402

CLASS_TITLES = {
    "HK-D1": "HK-D1 內部引用指向唔存在嘅條文 (dangling internal reference)",
    "HK-D2": "HK-D2 內部引用指向已廢除條文 (reference to repealed section)",
    "HK-D3": "HK-D3 引用已廢除／唔存在嘅章 (reference to repealed / unknown Cap)",
    "HK-D4": "HK-D4 中英文本差異 — 結構／數字 (bilingual structural / numeric divergence)",
    "HK-D5": "HK-D5 中英文本引用集差異 (bilingual reference-set divergence)",
    "HK-D6": "HK-D6 同一文書重複條號 (duplicate section number)",
    "HK-D7": "HK-D7 標題對稱性 (heading presence divergence)",
}


def main() -> None:
    data = read_json(FINDINGS / "findings.json")
    if not data:
        raise SystemExit("no data/findings/findings.json — run scripts/citation_audit.py first")
    items = data["findings"]
    triage = data.get("triage_log", [])
    agent_triage = read_json(FINDINGS / "agent_triage.json", {}) or {}
    at_items = agent_triage.get("items", [])
    at_by_id = {x.get("id"): x for x in at_items}
    by_class = Counter(f["class"] for f in items)
    by_cap = Counter(f["cap"] for f in items)
    by_reason = Counter((t.get("reason") or "")[:60] for t in triage)
    summary = {
        "generated_at": now_iso(),
        "detector_version": data.get("detector_version"),
        "snapshot": data.get("snapshot"),
        "scope_caps": data.get("scope_caps"),
        "epistemic_status": data.get("epistemic_status"),
        "counts": {"findings": len(items), "by_class": dict(sorted(by_class.items())),
                   "by_cap": dict(sorted(by_cap.items())), "triage_dismissed": len(triage),
                   "agent_triage_items": len(at_items)},
        "auto_triage_reasons": dict(by_reason),
        "agent_triage_precision_sample": agent_triage.get("summary", {}).get("precision_sample"),
        "coverage_note": "full Lean section detail + internal reference graph + kernel checks: Cap 279 and 279A only; other phase-1 Caps have section-count checks only",
        "snapshot_manifest": "data/snapshot_manifest.json",
    }
    write_json(REPORTS / "summary.json", summary)

    L: list[str] = []
    L.append("# Lean4HK_Law — Findings（覆核候選）")
    L.append("")
    L.append(f"Generated: {summary['generated_at']} · detector v{data.get('detector_version')}")
    L.append("")
    L.append("> **Epistemic status.** 以下全部係 **覆核候選（review candidates），唔係裁決，亦唔係法律意見**。")
    L.append("> Detector 只係從 pinned 官方文本（HKeL open data XML）機械式抽取差異；每條候選必須由 agent 讀上下文、")
    L.append("> 對照官方 e-Legislation verified copy，公開前更要經人手律師覆核。")
    L.append("")
    L.append("## 一、範圍（phase-1：香港教學法律）")
    L.append("")
    L.append("> **覆蓋範圍分清楚**：Lean 內完整 section detail、內部引用圖同 kernel 引用檢查只涵蓋 **Cap. 279 同 279A**；")
    L.append("> 其餘 phase-1 Cap 只有條文數量／狀態檢查。以下「候選數」係 detector 輸出，唔係法例問題數量。")
    L.append("")
    L.append("| Cap | 版本日期 | 條文數 (中/英) | 候選數 | Lean 覆蓋 |")
    L.append("|---|---|---|---|---|")
    ext_info = {}
    detail_caps = {"279", "279A"}
    for cap in data.get("scope_caps", []):
        snap = (data.get("snapshot") or {}).get(cap, {})
        try:
            z = json.loads((Path(__file__).resolve().parent.parent / "data" / "extracted" / f"cap_{cap}_zh-Hant.json").read_text(encoding="utf-8"))
            e = json.loads((Path(__file__).resolve().parent.parent / "data" / "extracted" / f"cap_{cap}_en.json").read_text(encoding="utf-8"))
            nz, ne = len(z["sections"]), len(e["sections"])
        except Exception:
            nz, ne = "?", "?"
        ext_info[cap] = (snap.get("zh-Hant") or snap.get("en") or "", nz, ne)
        cov = "section detail + refs + checks" if cap in detail_caps else "section count + status only"
        L.append(f"| {cap} | {ext_info[cap][0]} | {nz} / {ne} | {by_cap.get(cap, 0)} | {cov} |")
    L.append("")
    L.append("## 二、候選統計")
    L.append("")
    L.append("| 類別 | 數量 |")
    L.append("|---|---|")
    for cls, n in sorted(by_class.items()):
        L.append(f"| {CLASS_TITLES.get(cls, cls)} | {n} |")
    L.append(f"| 已自動剔除（triage log，附原因） | {len(triage)} |")
    L.append("")
    L.append("自動剔除原因分類：" + "；".join(f"{r} × {c}" for r, c in by_reason.most_common()) if by_reason else "")
    L.append("")
    L.append("> 每個候選嘅 `id` 係穩定 slug（class-cap-section-subtype），重跑 pipeline 唔會重新編號。")
    L.append("> `data/findings/agent_triage.json` 記錄人手抽樣覆核（reviewer／理由／官方 evidence URL／決定）。")
    L.append("")
    L.append("## 三、候選明細")
    L.append("")
    for cls in sorted(by_class):
        L.append(f"### {CLASS_TITLES.get(cls, cls)}")
        L.append("")
        for f in items:
            if f["class"] != cls:
                continue
            sec = f["section"] or "—"
            detail = f.get("detail") or {}
            if f["subtype"] == "numeric_token_divergence":
                ds = f"only_zh={detail.get('only_zh')} only_en={detail.get('only_en')}"
            else:
                ds = json.dumps(detail, ensure_ascii=False)[:300]
            L.append(f"- **{f['id']}** Cap. {f['cap']} {sec} · `{f['subtype']}` · {ds}")
            if f.get("quote_zh"):
                L.append(f"  - 中：{f['quote_zh'][:180]}")
            if f.get("quote_en"):
                L.append(f"  - EN: {f['quote_en'][:180]}")
        L.append("")
    if triage:
        L.append("## 四、Triage log（已剔除，附原因）")
        L.append("")
        for t in triage:
            L.append(f"- {t['class']} Cap. {t['cap']} {t.get('section') or '—'} — {t['reason']} · {json.dumps(t.get('detail', {}), ensure_ascii=False)[:200]}")
        L.append("")
    if at_items:
        L.append("## 五、人手抽樣覆核（agent_triage.json）")
        L.append("")
        ps = agent_triage.get("summary", {}).get("precision_sample") or {}
        if ps:
            L.append(f"Precision sample: {ps.get('detector')} · population {ps.get('population')} · sampled {ps.get('sampled')} · "
                     f"confirmed {ps.get('confirmed_candidate')} · dismissed {ps.get('dismissed')} — {ps.get('note', '')}")
            L.append("")
        L.append(f"Reviewer: {agent_triage.get('reviewer')} · reviewed_at: {agent_triage.get('generated_at')}")
        L.append("")
        for it in at_items:
            L.append(f"- **{it['id']}** → `{it['decision']}` — {it['reason']}")
            L.append(f"  - 官方來源：{it.get('evidence_url')}" + (f" · EN: {it['evidence_url_en']}" if it.get('evidence_url_en') else ""))
        L.append("")
    L.append("## 六、重現")
    L.append("")
    L.append("```bash")
    L.append("python scripts/pipeline.py --skip-fetch   # extract → audit → gen_lean → lake build → audit.py → report")
    L.append("```")
    L.append("")
    report = "\n".join(L) + "\n"
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "FINDINGS.md").write_text(report, encoding="utf-8", newline="\n")
    print(f"wrote report/FINDINGS.md ({len(report)} chars), data/reports/summary.json")


if __name__ == "__main__":
    main()
