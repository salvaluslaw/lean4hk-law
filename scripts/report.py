#!/usr/bin/env python3
"""Render the findings report in Traditional Chinese and English.

Outputs:
  report/FINDINGS.zh-Hant.md  繁體中文報告（含「法源 · Sources」）
  report/FINDINGS.en.md       English report (with 法源 · Sources)
  report/FINDINGS.md          language index
  data/reports/summary.json
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FINDINGS, REPORT_DIR, REPORTS, ROOT, read_json, write_json  # noqa: E402

LANGS = ("zh-Hant", "en")
TARGET_FILE = {"zh-Hant": "FINDINGS.zh-Hant.md", "en": "FINDINGS.en.md"}
DETAIL_CAPS = {"279", "279A", "486"}

CLASS_TITLES = {
    "zh-Hant": {
        "HK-D1": "HK-D1 內部引用指向不存在的條文（dangling internal reference）",
        "HK-D2": "HK-D2 內部引用指向已廢除條文（reference to repealed section）",
        "HK-D3": "HK-D3 引用已廢除或不存在章號（reference to repealed / unknown Cap）",
        "HK-D4": "HK-D4 中英文本差異 — 結構／數字（bilingual structural / numeric divergence）",
        "HK-D5": "HK-D5 中英文本引用集差異（bilingual reference-set divergence）",
        "HK-D6": "HK-D6 同一文書重複條號（duplicate section number）",
        "HK-D7": "HK-D7 標題對稱性（heading presence divergence）",
    },
    "en": {
        "HK-D1": "HK-D1 dangling internal reference",
        "HK-D2": "HK-D2 reference to repealed section",
        "HK-D3": "HK-D3 reference to repealed / unknown Cap",
        "HK-D4": "HK-D4 bilingual structural / numeric divergence",
        "HK-D5": "HK-D5 bilingual reference-set divergence",
        "HK-D6": "HK-D6 duplicate section number",
        "HK-D7": "HK-D7 heading presence divergence",
    },
}

REASON_CODES = (
    ("numeric difference limited to token '1'", "token_one_translation_style"),
    ("Chinese numeral-one versus an explicit English indefinite article", "token_one_translation_style"),
    ("XML <ref> markup asymmetry", "xml_ref_markup_asymmetry"),
    ("official XML subsection @name", "xml_subsection_attr_mismatch"),
    ("historical reference", "historical_savings_reference"),
)

REASON_LABELS = {
    "zh-Hant": {
        "token_one_translation_style": "數字差異僅限「1」（中文數字「一」對應英文冠詞或同義表述；翻譯風格）",
        "xml_ref_markup_asymmetry": "XML <ref> 標記不對稱：差異條號其實中英文本兩邊都有，只是其中一種語言用 <ref> 包裹",
        "xml_subsection_attr_mismatch": "官方 XML 的 subsection @name 屬性與顯示 <num> 標籤不符；抽取器採用顯示標籤",
        "historical_savings_reference": "保留條文／廢除條文語境中的歷史引用",
        "other": "其他",
    },
    "en": {
        "token_one_translation_style": "numeric difference limited to token “1” (Chinese numeral one vs English article/same; translation style)",
        "xml_ref_markup_asymmetry": "XML <ref> markup asymmetry: every differing section number appears in both language texts; only one language wraps it in a <ref> tag",
        "xml_subsection_attr_mismatch": "official XML subsection @name attribute disagrees with the displayed <num> label; the extractor uses the displayed label",
        "historical_savings_reference": "historical reference in savings/repeal context",
        "other": "other",
    },
}

DECISION_LABELS = {
    "zh-Hant": {
        "confirmed_candidate": "確認候選（confirmed_candidate；仍需律師覆核）",
        "dismissed": "剔除（dismissed）",
        "escalate_lawyer": "轉交律師（escalate_lawyer）",
        "outside_scope": "超出範圍（outside_scope）",
    },
    "en": {
        "confirmed_candidate": "confirmed candidate (still needs lawyer review)",
        "dismissed": "dismissed",
        "escalate_lawyer": "escalate to lawyer",
        "outside_scope": "outside scope",
    },
}


def reason_code(reason: str) -> str:
    for prefix, code in REASON_CODES:
        if reason.startswith(prefix):
            return code
    return "other"


def section_label(section: str, lang: str) -> str:
    if not section:
        return "—"
    if section.startswith("s") and section[1:].isalnum():
        rest = section[1:]
        return f"第 {rest} 條" if lang == "zh-Hant" else f"s.{rest}"
    return section


def cap_meta(sources: dict, cap: str, lang: str) -> dict:
    return (sources.get("caps", {}).get(cap, {}) or {}).get(lang, {}) or {}


def official_url(sources: dict, cap: str, lang: str) -> str:
    meta = cap_meta(sources, cap, lang)
    if meta.get("web"):
        return meta["web"]
    suffix = "zh-Hant-HK" if lang == "zh-Hant" else "en"
    return f"https://www.elegislation.gov.hk/hk/cap{cap}!{suffix}"


def cap_title(sources: dict, cap: str, lang: str) -> str:
    meta = cap_meta(sources, cap, lang)
    return meta.get("title") or f"Cap. {cap}"


def citation_line(sources: dict, cap: str, section: str, lang: str) -> str:
    title = cap_title(sources, cap, lang)
    if section.startswith("s") and section[1:].isalnum():
        rest = section[1:]
        if lang == "zh-Hant":
            return f"{title}（第 {cap} 章）第 {rest} 條；Cap. {cap} s.{rest}"
        return f"{title} (Cap. {cap}), s.{rest}"
    if lang == "zh-Hant":
        return f"{title}（第 {cap} 章）{section_label(section, lang)}"
    return f"{title} (Cap. {cap}), {section_label(section, lang)}"


def source_line(sources: dict, cap: str, section: str, lang: str) -> str:
    zh_meta = cap_meta(sources, cap, "zh-Hant")
    en_meta = cap_meta(sources, cap, "en")
    zver = zh_meta.get("version_date") or "?"
    ever = en_meta.get("version_date") or "?"
    ver = zver if zver == ever else f"{zver} / {ever}"
    zsha = (zh_meta.get("xml_sha256") or "unknown")[:12]
    esha = (en_meta.get("xml_sha256") or "unknown")[:12]
    zurl = official_url(sources, cap, "zh-Hant")
    eurl = official_url(sources, cap, "en")
    if lang == "zh-Hant":
        return ("**法源 · Sources**：" + citation_line(sources, cap, section, lang)
                + f"（版本 {ver}）— [中文官方文本]({zurl}) · [英文官方文本]({eurl})"
                + f" · XML SHA-256 `{zsha}`（中）／`{esha}`（英）")
    return ("**法源 · Sources**: "
            + citation_line(sources, cap, section, lang)
            + f" (version {ver}) — [Chinese official text]({zurl}) · [English official text]({eurl})"
            + f" · XML SHA-256 `{zsha}` (zh) / `{esha}` (en)")


def epistemic(data: dict, lang: str) -> list[str]:
    if lang == "zh-Hant":
        return [
            "> **認識論地位**：本報告全部條目均為 **覆核候選（review candidates），並非裁決，亦非法律意見**。",
            "> 偵測器只從 pinned 官方文本（HKeL open data XML）機械式抽取差異；每條候選必須先由代理閱讀上下文、",
            "> 對照官方 e-Legislation Verified Copy，公開前更須經人手律師覆核。候選數字為偵測器輸出，",
            "> 不代表「已發現多少條法例問題」。",
        ]
    return [
        "> **Epistemic status.** Every item in this report is a **review candidate, not a verdict and not legal advice**.",
        "> The detector only extracts mechanical differences from pinned official text (HKeL open data XML); each candidate",
        "> must be read in context by an agent against the official e-Legislation Verified Copy, and reviewed by a human",
        "> lawyer before publication. Candidate counts are detector output — they are not a count of legal defects.",
    ]


def render(data: dict, sources: dict, agent_triage: dict, lang: str) -> str:
    zh = lang == "zh-Hant"
    items = data["findings"]
    triage = data.get("triage_log", [])
    at_items = agent_triage.get("items", [])
    by_class = Counter(f["class"] for f in items)
    by_cap = Counter(f["cap"] for f in items)
    active_ids = {f["id"] for f in items}
    generated = data.get("generated_at") or "unknown"
    detector = data.get("detector_version")
    snapshot = data.get("snapshot") or {}
    scope_caps = data.get("scope_caps", [])

    L: list[str] = []
    if zh:
        L.append("# Lean4HK_Law — 覆核候選報告（繁體中文）")
        L.append("")
        L.append(f"[English version]({TARGET_FILE['en']}) · [語言索引](FINDINGS.md)")
        L.append("")
        L.append(f"語料快照：{generated} · 偵測器 v{detector}")
    else:
        L.append("# Lean4HK_Law — Findings Report (English)")
        L.append("")
        L.append(f"[繁體中文版]({TARGET_FILE['zh-Hant']}) · [Language index](FINDINGS.md)")
        L.append("")
        L.append(f"Corpus snapshot: {generated} · detector v{detector}")
    L.append("")

    L.extend(epistemic(data, lang))
    L.append("")

    # 1. Scope
    L.append("## 一、範圍（第一階段：香港教學及私隱法例）" if zh else "## 1. Scope (phase 1: Hong Kong education and privacy legislation)")
    L.append("")
    if zh:
        L.append("> **覆蓋範圍**：Lean 內完整 section detail、內部引用圖及 kernel 引用檢查涵蓋 **Cap. 279、279A 及 486**；")
        L.append("> 其餘第一階段 Cap 只有條文數量／狀態檢查。")
    else:
        L.append("> **Coverage.** Full Lean section detail, the internal reference graph and kernel reference checks")
        L.append("> cover **Cap. 279, 279A and 486**; the other phase-1 Caps have section-count/status checks only.")
    L.append("")
    if zh:
        L.append("| Cap | 法例名稱 | 版本日期 | 條文數（中／英） | 候選數 | Lean 覆蓋 |")
    else:
        L.append("| Cap | Title | Version date | Sections (zh / en) | Candidates | Lean coverage |")
    L.append("|---|---|---|---|---|---|")
    for cap in scope_caps:
        zmeta = cap_meta(sources, cap, "zh-Hant")
        emeta = cap_meta(sources, cap, "en")
        ver = (zmeta.get("version_date") or (snapshot.get(cap, {}) or {}).get("zh-Hant") or "?")
        try:
            z = json.loads((ROOT / "data" / "extracted" / f"cap_{cap}_zh-Hant.json").read_text(encoding="utf-8"))
            e = json.loads((ROOT / "data" / "extracted" / f"cap_{cap}_en.json").read_text(encoding="utf-8"))
            nz, ne = len(z["sections"]), len(e["sections"])
        except Exception:
            nz, ne = "?", "?"
        title = cap_title(sources, cap, lang)
        if zh:
            cov = "完整 section detail ＋引用圖＋kernel 檢查" if cap in DETAIL_CAPS else "僅條文數量＋狀態"
        else:
            cov = "section detail + refs + checks" if cap in DETAIL_CAPS else "section count + status only"
        L.append(f"| {cap} | {title} | {ver} | {nz} / {ne} | {by_cap.get(cap, 0)} | {cov} |")
    L.append("")

    # 2. Statistics
    L.append("## 二、候選統計" if zh else "## 2. Candidate statistics")
    L.append("")
    L.append("| 類別 | 數量 |" if zh else "| Class | Count |")
    L.append("|---|---|")
    for cls, n in sorted(by_class.items()):
        L.append(f"| {CLASS_TITLES[lang].get(cls, cls)} | {n} |")
    L.append(f"| {'已自動剔除（triage log，附原因）' if zh else 'Auto-dismissed (triage log, with reason)'} | {len(triage)} |")
    L.append("")
    if triage:
        rc = Counter(reason_code(t.get("reason") or "") for t in triage)
        if zh:
            L.append("自動剔除原因分類：" + "；".join(
                f"{REASON_LABELS['zh-Hant'].get(code, code)} × {n}" for code, n in rc.most_common()))
        else:
            L.append("Auto-dismiss reason categories: " + "; ".join(
                f"{REASON_LABELS['en'].get(code, code)} × {n}" for code, n in rc.most_common()))
        L.append("")
    if zh:
        L.append("> 每個候選的 `id` 為穩定 slug（class-cap-section-subtype），重跑 pipeline 不會重新編號。")
        L.append("> `data/findings/agent_triage.json` 保存歷史抽樣覆核記錄（覆核者、理由、官方 evidence URL、決定）；舊決定不適用於現行候選。")
    else:
        L.append("> Each candidate `id` is a stable slug (class-cap-section-subtype); re-running the pipeline does not renumber it.")
        L.append("> `data/findings/agent_triage.json` preserves historical sample reviews (reviewer, reason, official evidence URL, decision); old decisions do not apply to current candidates.")
    L.append("")

    # 3. Candidate details
    L.append("## 三、候選明細" if zh else "## 3. Candidate details")
    L.append("")
    for cls in sorted(by_class):
        L.append(f"### {CLASS_TITLES[lang].get(cls, cls)}")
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
            L.append(f"- **{f['id']}** — Cap. {f['cap']} {section_label(f['section'], lang)} · `{f['subtype']}` · {ds}")
            if f.get("quote_zh"):
                quote_zh = f["quote_zh"][:220].rstrip()
                if zh:
                    L.append(f"  - 中文原文：{quote_zh}")
                else:
                    L.append(f"  - Chinese text: {quote_zh}")
            if f.get("quote_en"):
                quote_en = f["quote_en"][:220].rstrip()
                if zh:
                    L.append(f"  - 英文原文：{quote_en}")
                else:
                    L.append(f"  - English text: {quote_en}")
            L.append(f"  - {source_line(sources, f['cap'], sec, lang)}")
        L.append("")

    # 4. Triage log
    if triage:
        L.append("## 四、自動剔除記錄（triage log，附原因）" if zh else "## 4. Auto-dismissed items (triage log, with reasons)")
        L.append("")
        if zh:
            L.append("以下條目由確定性規則自動剔除，全文保留於 `data/findings/triage_log.json`。")
        else:
            L.append("The items below were auto-dismissed by deterministic rules; the full log is kept in `data/findings/triage_log.json`.")
        L.append("")
        groups: dict[str, list[dict]] = {}
        for t in triage:
            groups.setdefault(reason_code(t.get("reason") or ""), []).append(t)
        L.append("| 原因 | 數量 |" if zh else "| Reason | Count |")
        L.append("|---|---|")
        for code, rows in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            L.append(f"| {REASON_LABELS[lang].get(code, code)} | {len(rows)} |")
        L.append("")
        for code, rows in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            L.append(f"### {REASON_LABELS[lang].get(code, code)}（{len(rows)}）" if zh
                     else f"### {REASON_LABELS[lang].get(code, code)} ({len(rows)})")
            L.append("")
            for t in rows:
                d = json.dumps(t.get("detail", {}), ensure_ascii=False)[:200]
                L.append(f"- {t.get('class')} Cap. {t.get('cap')} {section_label(t.get('section') or '', lang)} — {d}")
            L.append("")

    # 5. Review records (current detector + historical)
    cur = agent_triage.get("current_reviews") or {}
    cur_items = cur.get("items") or []
    if at_items or cur_items:
        L.append("## 五、覆核記錄（agent_triage.json）" if zh else "## 5. Review records (agent_triage.json)")
        L.append("")
        if cur_items:
            det = cur.get("detector_version") or "?"
            if zh:
                L.append(f"### 5.1 現行候選覆核記錄（detector v{det}；Cap. 486）")
                L.append("")
                L.append("> 本小節為代理對現行偵測器輸出候選的逐條覆核記錄，只屬覆核記錄，並非裁決或法律意見；"
                         "公開前仍須人手律師覆核。已不在現行候選清單的條目註明 resolved 原因。")
            else:
                L.append(f"### 5.1 Current candidate reviews (detector v{det}; Cap. 486)")
                L.append("")
                L.append("> These are the agent's item-by-item review records for candidates produced by the current detector; "
                         "they are review records only, not verdicts and not legal advice, and human lawyer review is still required. "
                         "Items no longer present in the current candidate list carry a 'resolved' reason.")
            L.append("")
            if zh:
                L.append(f"覆核者：{cur.get('reviewer') or agent_triage.get('reviewer')} · 覆核日期：{cur.get('reviewed_at') or '?'} · "
                         f"偵測器 v{det} · 共 {len(cur_items)} 條")
            else:
                L.append(f"Reviewer: {cur.get('reviewer') or agent_triage.get('reviewer')} · Reviewed: {cur.get('reviewed_at') or '?'} · "
                         f"detector v{det} · {len(cur_items)} items")
            L.append("")
            for it in cur_items:
                dec = DECISION_LABELS[lang].get(it.get("decision"), it.get("decision"))
                L.append(f"- **{it['id']}** → `{dec}` — {it.get('reason')}")
                if it["id"] not in active_ids:
                    L.append("  - " + ("註：此項已不在現行候選清單（見上述 resolved 原因）。" if zh
                                       else "Note: no longer present in the current candidate list (see the resolved reason above)."))
                if it.get("reviewed_at"):
                    L.append(f"  - {'覆核日期' if zh else 'Reviewed'}: {it['reviewed_at']}")
                zurl = it.get("evidence_url") or official_url(sources, it.get("cap", ""), "zh-Hant")
                eurl = it.get("evidence_url_en") or official_url(sources, it.get("cap", ""), "en")
                if zh:
                    L.append(f"  - 法源 · Sources：[中文官方文本]({zurl}) · [英文官方文本]({eurl})")
                else:
                    L.append(f"  - 法源 · Sources: [Chinese official text]({zurl}) · [English official text]({eurl})")
            L.append("")
        if at_items:
            L.append("### 5.2 歷史覆核記錄（舊版偵測器；不適用於現行候選）" if zh
                     else "### 5.2 Historical review records (older detectors; do not apply to current candidates)")
            L.append("")
            if zh:
                L.append("> 本小節保存舊版偵測器的覆核記錄，不表示現行候選已覆核；舊決定不適用於現行候選，即使同一 ID 仍出現。")
            else:
                L.append("> This subsection preserves reviews from older detector versions; it does not show that current candidates have been reviewed, and old decisions do not apply to current candidates, even when the same ID remains present.")
            L.append("")
            ps = (agent_triage.get("summary") or {}).get("precision_sample") or {}
            if ps:
                if zh:
                    L.append(
                        f"歷史精確度抽樣：偵測器 {ps.get('detector')}（當時母體 {ps.get('population')} 條）抽樣 {ps.get('sampled')} 條；"
                        f"確認候選 {ps.get('confirmed_candidate')}、剔除 {ps.get('dismissed')}"
                        f"（其中 {ps.get('dismissed_because_normaliser_fixed_after_review', 0)} 條經 normaliser 修正後已消失）"
                        f" — 估計精確度約 {ps.get('precision_estimate')}（樣本小，僅供參考）。"
                    )
                else:
                    L.append(
                        f"Historical precision sample: detector {ps.get('detector')} (then-current population {ps.get('population')}) sampled {ps.get('sampled')}; "
                        f"confirmed {ps.get('confirmed_candidate')}, dismissed {ps.get('dismissed')} "
                        f"(of which {ps.get('dismissed_because_normaliser_fixed_after_review', 0)} disappeared after the normaliser fix)"
                        f" — estimated precision about {ps.get('precision_estimate')} (small n, indicative only)."
                    )
                if ps.get("note"):
                    L.append("")
                    L.append(ps["note"])
                L.append("")
            if zh:
                L.append(f"覆核者：{agent_triage.get('reviewer')} · 覆核日期：{agent_triage.get('generated_at')}")
            else:
                L.append(f"Reviewer: {agent_triage.get('reviewer')} · Reviewed: {agent_triage.get('generated_at')}")
            L.append("")
            for it in at_items:
                dec = DECISION_LABELS[lang].get(it.get("decision"), it.get("decision"))
                L.append(f"- **{it['id']}** → `{dec}` — {it.get('reason')}")
                if it["id"] not in active_ids:
                    L.append("  - " + ("註：此項已不在現行候選清單（見上述原因）。" if zh
                                       else "Note: no longer present in the current candidate list (see reason above)."))
                if it.get("reviewed_at"):
                    L.append(f"  - {'覆核日期' if zh else 'Reviewed'}: {it['reviewed_at']}")
                zurl = it.get("evidence_url") or official_url(sources, it.get("cap", ""), "zh-Hant")
                eurl = it.get("evidence_url_en") or official_url(sources, it.get("cap", ""), "en")
                if zh:
                    L.append(f"  - 法源 · Sources：[中文官方文本]({zurl}) · [英文官方文本]({eurl})")
                else:
                    L.append(f"  - 法源 · Sources: [Chinese official text]({zurl}) · [English official text]({eurl})")
            L.append("")

    # 6. Sources section (法源 · Sources)
    if zh:
        L.append("## 六、法源 · Sources")
        L.append("")
        L.append("**法律準確版本**：依《法例發布條例》（第 614 章）第 5 條，e-Legislation 上的 **Verified Copy PDF** 為準；")
        L.append("本計劃使用的 HKeL open data XML 僅作資訊及機器比對用途。任何對外引用或 finding 必須同時附官方 e-Legislation 連結。")
    else:
        L.append("## 6. 法源 · Sources")
        L.append("")
        L.append("**Authoritative version.** Under the Legislation Publication Ordinance (Cap. 614), s.5, the **Verified Copy PDF**")
        L.append("on e-Legislation is authoritative; the HKeL open data XML used here is for information and machine comparison only.")
        L.append("Every external citation or finding must carry the official e-Legislation link.")
    L.append("")
    L.append("### 6.1 官方資料集與下載端點" if zh else "### 6.1 Official dataset and download endpoints")
    L.append("")
    L.append("| 用途 | URL | 更新時間 |" if zh else "| Purpose | URL | Updated |")
    L.append("|---|---|---|")
    idx = sources.get("index") or {}
    for lcode, label_zh, label_en in (("zh-Hant", "法例清單（繁體中文）", "Legislation list (Traditional Chinese)"),
                                       ("en", "法例清單（英文）", "Legislation list (English)")):
        meta = idx.get(lcode) or {}
        if not meta:
            continue
        L.append(f"| {label_zh if zh else label_en} | {meta.get('url')} | {meta.get('updatedDateTime') or '?'} |")
    for name, meta in sorted((sources.get("zips") or {}).items()):
        L.append(f"| XML ZIP `{name}` | {meta.get('url')} | {meta.get('fileDate') or '?'} |")
    L.append("")
    if zh:
        L.append("- 資料集：data.gov.hk「Hong Kong e-Legislation — Hong Kong Legislation (Current Version)」（律政司）。")
        L.append("- 下載政策：只連 `resource.data.one.gov.hk` 及 `elegislation.gov.hk` / `www.elegislation.gov.hk`。")
        L.append("- ZIP 驗證：`data/sources.json` 的 `zips` 區記錄官方公佈與實際 `sha256`、位元組數、`verified` 旗標。")
    else:
        L.append("- Dataset: data.gov.hk “Hong Kong e-Legislation — Hong Kong Legislation (Current Version)” (Department of Justice).")
        L.append("- Download policy: only `resource.data.one.gov.hk` and `elegislation.gov.hk` / `www.elegislation.gov.hk` are contacted.")
        L.append("- ZIP verification: the `zips` block in `data/sources.json` records official vs actual `sha256`, byte size and the `verified` flag.")
    L.append("")
    L.append("### 6.2 本報告採用的法例版本與官方連結" if zh else "### 6.2 Legislation versions and official links used in this report")
    L.append("")
    L.append("| Cap | 法例 / Ordinance | 版本日期 | 狀態 | 中文官方文本 | English official text |" if zh
             else "| Cap | Ordinance | Version date | Status | Chinese official text | English official text |")
    L.append("|---|---|---|---|---|---|")
    for cap in scope_caps:
        zmeta = cap_meta(sources, cap, "zh-Hant")
        emeta = cap_meta(sources, cap, "en")
        ver = zmeta.get("version_date") or emeta.get("version_date") or "?"
        status = zmeta.get("version_status") or emeta.get("version_status") or "?"
        if zh and status == "InEffect":
            status = "生效中（InEffect）"
        title = cap_title(sources, cap, lang)
        L.append(f"| {cap} | {title} | {ver} | {status} | [zh-Hant-HK]({official_url(sources, cap, 'zh-Hant')}) | "
                 f"[en]({official_url(sources, cap, 'en')}) |")
    L.append("")
    L.append("### 6.3 XML provenance（SHA-256）" if zh else "### 6.3 XML provenance (SHA-256)")
    L.append("")
    L.append("| Cap | 語言 | 檔案 | 位元組 | SHA-256 |" if zh else "| Cap | Language | File | Bytes | SHA-256 |")
    L.append("|---|---|---|---|---|")
    for cap in scope_caps:
        for lcode in LANGS:
            meta = cap_meta(sources, cap, lcode)
            if not meta:
                continue
            L.append(f"| {cap} | {lcode} | `{meta.get('xml_file') or '?'}` | {meta.get('xml_bytes') or '?'} | "
                     f"`{meta.get('xml_sha256') or '?'}` |")
    L.append("")
    L.append("### 6.4 引用格式" if zh else "### 6.4 Citation format")
    L.append("")
    if zh:
        L.append("- 法例：《教育條例》（第279章）第40AL(3)條；Cap. 279 s.40AL(3).")
        L.append("- 附屬法例：《教育規例》（第279A章）第88(c)條；Cap. 279A s.88(c).")
        L.append("- 每次引用附 `https://www.elegislation.gov.hk/hk/cap<CAP>!zh-Hant-HK`（英文版 `...!en`）。")
    else:
        L.append("- Ordinance: Education Ordinance (Cap. 279), s.40AL(3).")
        L.append("- Subsidiary legislation: Education Regulations (Cap. 279A), s.88(c).")
        L.append("- Always cite `https://www.elegislation.gov.hk/hk/cap<CAP>!en` (Chinese: `...!zh-Hant-HK`).")
    L.append("")
    L.append("### 6.5 限制" if zh else "### 6.5 Limitations")
    L.append("")
    if zh:
        L.append("- 本報告不涵蓋：事實認定、裁量、判例、法律權威解釋、送達日及期間計算")
        L.append("  （例如《釋義及通則條例》第 71 條）——此等事項屬 L5，明示留在 kernel 之外。")
        L.append("- `version_date` 為文本生效日期，不一定等於某一事件適用的歷史版本；歷史適用問題須人手處理。")
        L.append("- `data/snapshot_manifest.json` 為經審核的期望值真源；`report/FINDINGS.md` 為語言索引，")
        L.append("  內容以本頁及 `report/FINDINGS.en.md` 為準。")
    else:
        L.append("- Not covered by this report: facts, discretion, case law, authoritative legal interpretation, day-of-service")
        L.append("  and period computation (e.g. Interpretation and General Clauses Ordinance, s.71) — these are L5 and explicitly outside the kernel.")
        L.append("- `version_date` is the commencement/version date of the text, not necessarily the version applicable to a particular event;")
        L.append("  historical application is a human-review matter.")
        L.append("- `data/snapshot_manifest.json` is the reviewed source of expected values; `report/FINDINGS.md` is the language index,")
        L.append("  and this page plus `report/FINDINGS.zh-Hant.md` are the report pages.")
    L.append("")

    # 7. Reproduction
    L.append("## 七、重現" if zh else "## 7. Reproduction")
    L.append("")
    L.append("```bash")
    L.append("python scripts/pipeline.py   # verify_corpus -> extract -> snapshot_manifest -> citation_audit -> gen_lean -> gen_audit -> lake build -> audit.py -> report")
    L.append("```")
    L.append("")
    return "\n".join(L) + "\n"


def render_index(data: dict, agent_triage: dict, counts: dict) -> str:
    at_items = agent_triage.get("items") or []
    dec = Counter(i.get("decision") for i in at_items)
    cur = agent_triage.get("current_reviews") or {}
    cur_items = cur.get("items") or []
    cdec = Counter(i.get("decision") for i in cur_items)
    L: list[str] = []
    L.append("# Lean4HK_Law — Findings / 覆核候選報告")
    L.append("")
    L.append(f"Corpus snapshot: {data.get('generated_at') or 'unknown'} · detector v{data.get('detector_version')}")
    L.append("")
    L.append("| | 繁體中文 | English |")
    L.append("|---|---|---|")
    L.append(f"| 報告頁 / Report page | [FINDINGS.zh-Hant.md]({TARGET_FILE['zh-Hant']}) | [FINDINGS.en.md]({TARGET_FILE['en']}) |")
    L.append(f"| 覆核候選 / Candidates | {counts['findings']} | {counts['findings']} |")
    L.append(f"| 自動剔除 / Auto-dismissed | {counts['triage_dismissed']} | {counts['triage_dismissed']} |")
    if cur_items:
        L.append(f"| 現行候選覆核（detector v{cur.get('detector_version')}；Cap. 486） / Current candidate reviews | {len(cur_items)}"
                 f"（確認 {cdec.get('confirmed_candidate', 0)}／剔除 {cdec.get('dismissed', 0)}） | "
                 f"{len(cur_items)} (confirmed {cdec.get('confirmed_candidate', 0)} / dismissed {cdec.get('dismissed', 0)}) |")
    L.append(f"| 歷史覆核記錄 / Historical review records | {len(at_items)}"
             f"（確認 {dec.get('confirmed_candidate', 0)}／剔除 {dec.get('dismissed', 0)}） | "
             f"{len(at_items)} (confirmed {dec.get('confirmed_candidate', 0)} / dismissed {dec.get('dismissed', 0)}) |")
    L.append("")
    L.append("> 歷史覆核記錄不表示現行候選已覆核；舊決定不適用於現行候選，即使同一 ID 仍出現。")
    L.append("> Historical review records do not show that current candidates have been reviewed; old decisions do not apply to current candidates, even when the same ID remains present.")
    L.append("")
    if cur_items:
        L.append("> 現行候選覆核記錄為代理對現行偵測器輸出候選的逐條覆核，只屬覆核記錄，並非裁決或法律意見；公開前仍須人手律師覆核。")
        L.append("> Current candidate reviews are the agent's item-by-item review records for the current detector's candidates; they are not verdicts and not legal advice, and human lawyer review is still required.")
        L.append("")
    L.append("> 兩頁均附 **「法源 · Sources」** 一節：官方 e-Legislation 連結、HKeL 資料集端點、XML SHA-256、引用格式及 L5 限制。")
    L.append("> Both language pages include a **法源 · Sources** section: official e-Legislation links, HKeL dataset")
    L.append("> endpoints, XML SHA-256 provenance, citation format and L5 limitations.")
    L.append("")
    L.append("> **Epistemic status.** 全部條目為覆核候選，並非裁決，亦非法律意見；公開前須人手律師覆核。")
    L.append("> Every item is a review candidate, not a verdict and not legal advice; human lawyer review is required before publication.")
    L.append("")
    return "\n".join(L) + "\n"


def main() -> None:
    data = read_json(FINDINGS / "findings.json")
    if not data:
        raise SystemExit("no data/findings/findings.json — run scripts/citation_audit.py first")
    sources = read_json(ROOT / "data" / "sources.json", {}) or {}
    items = data["findings"]
    triage = data.get("triage_log", [])
    agent_triage = read_json(FINDINGS / "agent_triage.json", {}) or {}
    at_items = agent_triage.get("items", [])
    by_class = Counter(f["class"] for f in items)
    by_cap = Counter(f["cap"] for f in items)
    by_reason = Counter(t.get("reason") or "" for t in triage)
    precision_sample = agent_triage.get("summary", {}).get("precision_sample")
    if precision_sample is not None:
        precision_sample = {**precision_sample, "historical": True, "applies_to_current_candidates": False}
    cur_reviews = agent_triage.get("current_reviews") or {}
    cur_items = cur_reviews.get("items") or []
    cur_decisions = Counter(i.get("decision") for i in cur_items)
    cur_ids = {i.get("id") for i in cur_items}
    summary = {
        "generated_at": data.get("generated_at") or "unknown",
        "detector_version": data.get("detector_version"),
        "snapshot": data.get("snapshot"),
        "scope_caps": data.get("scope_caps"),
        "epistemic_status": data.get("epistemic_status"),
        "counts": {"findings": len(items), "by_class": dict(sorted(by_class.items())),
                   "by_cap": dict(sorted(by_cap.items())), "triage_dismissed": len(triage),
                   "current_triage_items": len(cur_items),
                   "historical_agent_triage_items": len(at_items)},
        "auto_triage_reasons": dict(by_reason),
        "current_reviews": {
            "detector_version": cur_reviews.get("detector_version"),
            "reviewed_at": cur_reviews.get("reviewed_at"),
            "items": len(cur_items),
            "in_current_findings": sum(1 for f in items if f["id"] in cur_ids),
            "by_decision": dict(sorted(cur_decisions.items())),
            "scope_note": {
                "zh-Hant": "代理對現行偵測器輸出候選的逐條覆核記錄；只屬覆核記錄，並非裁決或法律意見。",
                "en": "Agent review records for candidates produced by the current detector; review records only, not verdicts and not legal advice.",
            },
        },
        "historical_agent_triage_precision_sample": precision_sample,
        "historical_agent_triage_scope": {
            "zh-Hant": "僅屬歷史覆核記錄；不表示現行候選已覆核，舊決定不適用於現行候選。",
            "en": "Historical review records only; they do not show that current candidates have been reviewed, and old decisions do not apply to current candidates.",
        },
        "coverage_note": "full Lean section detail + internal reference graph + kernel checks: Cap 279, 279A and 486; other phase-1 Caps have section-count checks only",
        "snapshot_manifest": "data/snapshot_manifest.json",
        "reports": {"zh-Hant": "report/" + TARGET_FILE["zh-Hant"],
                    "en": "report/" + TARGET_FILE["en"],
                    "index": "report/FINDINGS.md"},
    }
    write_json(REPORTS / "summary.json", summary)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    wrote = []
    for lang in LANGS:
        text = render(data, sources, agent_triage, lang)
        path = REPORT_DIR / TARGET_FILE[lang]
        path.write_text(text, encoding="utf-8", newline="\n")
        wrote.append(f"report/{TARGET_FILE[lang]} ({len(text)} chars)")
    index_text = render_index(data, agent_triage, summary["counts"])
    (REPORT_DIR / "FINDINGS.md").write_text(index_text, encoding="utf-8", newline="\n")
    wrote.append(f"report/FINDINGS.md ({len(index_text)} chars)")
    print("wrote " + ", ".join(wrote) + ", data/reports/summary.json")


if __name__ == "__main__":
    main()
