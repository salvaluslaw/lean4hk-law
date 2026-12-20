#!/usr/bin/env python3
"""Normalisers for bilingual numeric comparison (HK-D4).

The raw token counter produced noise: the same value is written as
`8月15日` / `15 August 2024`, as `九十日` / `90 days`, as `1993年第42號` /
`42 of 1993`, and Chinese text carries inline amendment history
(`(由1993年第42號第7條修訂)`) that English keeps in a source note. This module
canonicalises those forms before tokens are compared.

It only removes *formatting* differences. Anything still divergent after
normalisation stays a review candidate for a human to read in context.
"""
from __future__ import annotations

import re
from collections import Counter

MONTHS = {
    "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
    "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12,
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7, "aug": 8,
    "sep": 9, "sept": 9, "oct": 10, "nov": 11, "dec": 12,
}
_MONTH_ALT = "|".join(sorted(MONTHS, key=len, reverse=True))

# ---------------------------------------------------------------- editorial notes
ZH_NOTE_RE = re.compile(
    r"[（(]\s*(?:由[^()（）]{0,70}?(?:修訂|增補|廢除|代替|加入|重編|編輯修訂紀錄)"
    r"|\d{4}年第\d+號編輯修訂紀錄)\s*[)）]"
)
EN_NOTE_RE = re.compile(
    r"\(\s*(?:Amended|Added|Repealed|Substituted|Replaced|Restored|Renumbered|"
    r"E\.R\.)[^()]{0,90}?\)"
)

def strip_editorial_notes(text: str) -> str:
    text = ZH_NOTE_RE.sub(" ", text or "")
    text = EN_NOTE_RE.sub(" ", text)
    return text

# ---------------------------------------------------------------- instrument refs
ZH_INSTR_RE = re.compile(r"[（(]?\s*(\d{4})\s*年\s*第\s*([0-9]+)\s*號[^)）]{0,12}[)）]?")
EN_INSTR_PAREN_RE = re.compile(r"\(\s*(?:L\.N\.\s*)?([0-9]{1,4})\s+of\s+(\d{4})\s*\)")
EN_INSTR_LN_RE = re.compile(r"\bL\.N\.\s*([0-9]{1,4})\s+of\s+(\d{4})\b")

def normalize_instrument_refs(text: str) -> str:
    def zh_repl(m: re.Match) -> str:
        return f"INSTR:{m.group(1)}/{m.group(2)}"
    def en_paren(m: re.Match) -> str:
        return f"INSTR:{m.group(2)}/{m.group(1)}"
    def en_ln(m: re.Match) -> str:
        return f"INSTR:{m.group(2)}/{m.group(1)}"
    text = ZH_INSTR_RE.sub(zh_repl, text or "")
    text = EN_INSTR_PAREN_RE.sub(en_paren, text)
    text = EN_INSTR_LN_RE.sub(en_ln, text)
    return text

# ---------------------------------------------------------------- Chinese-specific rewrites
# zh has ASCII parenthetical English glosses for defined terms, e.g.
# "幼稚園教育 (kindergarten education)" — drop them before numeric comparison.
ZH_ASCII_GLOSS_RE = re.compile(r"\(\s*[A-Za-z][A-Za-z0-9 .,'’/&\-()]*\)")
# "N人或多於N人" is written in English as "N or more persons" (single number).
ZH_OR_MORE_RE = re.compile(r"(?<!\d)(\d+)([人日年月間名個所校次份條款項成]?)(?:或多於|或超過)\s*\1\2")
# "100分之五十" = "50 per cent".
ZH_PERCENT_RE = re.compile(r"(?:100|百)\s*分之\s*([零〇一二兩三四五六七八九十百千]+)")

def strip_zh_ascii_gloss(text: str) -> str:
    return ZH_ASCII_GLOSS_RE.sub(" ", text or "")

# ---------------------------------------------------------------- dates
ZH_DATE_RE = re.compile(r"(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日")
ZH_MONTH_RE = re.compile(r"(\d{4})\s*年\s*(\d{1,2})\s*月(?!\s*\d{1,2}\s*日)")
EN_DATE_DMY_RE = re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+(" + _MONTH_ALT + r")\s+(\d{4})\b", re.I)
EN_DATE_MDY_RE = re.compile(r"\b(" + _MONTH_ALT + r")\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})\b", re.I)
EN_MONTH_YEAR_RE = re.compile(r"\b(" + _MONTH_ALT + r")\s+(\d{4})\b", re.I)
ISO_DATE_RE = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")

def _iso(y, m, d):
    return f"DATE:{int(y):04d}-{int(m):02d}" + (f"-{int(d):02d}" if d is not None else "")

def normalize_dates(text: str) -> str:
    text = text or ""
    text = ZH_DATE_RE.sub(lambda m: _iso(m.group(1), m.group(2), m.group(3)), text)
    text = ZH_MONTH_RE.sub(lambda m: _iso(m.group(1), m.group(2), None), text)
    text = EN_DATE_DMY_RE.sub(
        lambda m: _iso(m.group(3), MONTHS[m.group(2).lower()], m.group(1)), text)
    text = EN_DATE_MDY_RE.sub(
        lambda m: _iso(m.group(3), MONTHS[m.group(1).lower()], m.group(2)), text)
    text = EN_MONTH_YEAR_RE.sub(
        lambda m: _iso(m.group(2), MONTHS[m.group(1).lower()], None), text)
    text = ISO_DATE_RE.sub(lambda m: _iso(m.group(1), m.group(2), m.group(3)), text)
    return text

EN_DAY_MONTH_RE = re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+(" + _MONTH_ALT + r")\b", re.I)
EN_MONTH_DAY_RE = re.compile(r"\b(" + _MONTH_ALT + r")\s+(\d{1,2})(?:st|nd|rd|th)?\b", re.I)

# Capitalised month names only, for the day/month-word pass, so that a number
# followed by the modal verb "may" (e.g. "Schedule 6 may be") is not turned
# into a date. Legal English capitalises month names ("15 August", "6 May").
_MONTH_CAP_ALT = "|".join(sorted([m.capitalize() for m in MONTHS], key=len, reverse=True))
EN_DAY_MONTH_CAP_RE = re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+(" + _MONTH_CAP_ALT + r")\b")
EN_MONTH_DAY_CAP_RE = re.compile(r"\b(" + _MONTH_CAP_ALT + r")\s+(\d{1,2})(?:st|nd|rd|th)?\b")


def normalize_month_words(text: str) -> str:
    """Replace capitalised month names next to a day number (zh writes 8月15日)."""
    text = EN_DAY_MONTH_CAP_RE.sub(
        lambda m: f"{m.group(1)} {MONTHS[m.group(2).lower()]}", text)
    text = EN_MONTH_DAY_CAP_RE.sub(
        lambda m: f"{MONTHS[m.group(1).lower()]} {m.group(2)}", text)
    return text

# ---------------------------------------------------------------- English number words
EN_SMALL = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
    "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17,
    "eighteen": 18, "nineteen": 19,
}
EN_TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
           "seventy": 70, "eighty": 80, "ninety": 90}
_EN_WORD_ALT = "|".join(sorted(list(EN_SMALL) + list(EN_TENS), key=len, reverse=True))
EN_TENS_HYPHEN_RE = re.compile(r"\b(" + "|".join(sorted(EN_TENS, key=len, reverse=True)) + r")-(" + "|".join(sorted(EN_SMALL, key=len, reverse=True)) + r")\b", re.I)
EN_WORD_RE = re.compile(r"\b(" + _EN_WORD_ALT + r")\b", re.I)
EN_HUNDRED_RE = re.compile(r"\b(one|two|three|four|five|six|seven|eight|nine)\s+hundred\b", re.I)

EN_ORDINALS = {
    "first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6,
    "seventh": 7, "eighth": 8, "ninth": 9, "tenth": 10, "eleventh": 11, "twelfth": 12,
    "thirteenth": 13, "fourteenth": 14, "fifteenth": 15, "sixteenth": 16,
    "seventeenth": 17, "eighteenth": 18, "nineteenth": 19, "twentieth": 20,
    "thirtieth": 30, "fortieth": 40, "fiftieth": 50, "sixtieth": 60,
    "seventieth": 70, "eightieth": 80, "ninetieth": 90,
}
_ORD_ALT = "|".join(sorted(EN_ORDINALS, key=len, reverse=True))
EN_TENS_ORD_RE = re.compile(r"\b(" + "|".join(sorted(EN_TENS, key=len, reverse=True)) + r")-(" + "|".join(sorted(list(EN_ORDINALS) + ["first","second","third","fourth","fifth","sixth","seventh","eighth","ninth"], key=len, reverse=True)) + r")\b", re.I)
EN_ORD_RE = re.compile(r"\b(" + _ORD_ALT + r")\b", re.I)

def normalize_en_ordinals(text: str) -> str:
    """first -> 1, twenty-first -> 21 (zh writes 第1, 第21)."""
    text = text or ""
    # Phrases where an English ordinal is not a number: keep them free of digits
    # and use the same token in both languages (zh 第三者 / 前者 / 首次定罪 / 原訟法庭).
    text = re.sub(r"\bCourt\s+of\s+First\s+Instance\b", "CourtCOFI", text, flags=re.I)
    text = re.sub(r"\bthird[\s-]+part(?:y|ies)\b", "thirdparty", text, flags=re.I)
    text = re.sub(r"\bthird[\s-]+persons?\b", "thirdparty", text, flags=re.I)
    text = re.sub(r"\bfirst[\s-]+mentioned\b", "former", text, flags=re.I)
    text = re.sub(r"\bsecond[\s-]+mentioned\b", "latter", text, flags=re.I)
    text = re.sub(r"\bfirst\s+conviction\b", "initial conviction", text, flags=re.I)
    text = re.sub(r"\bsecond\s+or\s+subsequent\s+conviction\b", "later conviction", text, flags=re.I)

    def tens_ord(m: re.Match) -> str:
        tens = EN_TENS.get(m.group(1).lower(), 0)
        tail = m.group(2).lower()
        if tail in EN_ORDINALS:
            return str(tens + EN_ORDINALS[tail])
        return str(tens)  # e.g. "twenty-first" handled below
    text = EN_TENS_ORD_RE.sub(lambda m: str(EN_TENS.get(m.group(1).lower(), 0) + EN_SMALL.get(m.group(2).lower(), EN_ORDINALS.get(m.group(2).lower(), 0))), text)
    text = EN_ORD_RE.sub(lambda m: str(EN_ORDINALS[m.group(1).lower()]), text)
    return text.replace("CourtCOFI", "Court of First Instance")

def normalize_en_number_words(text: str) -> str:
    """Convert spelled-out English numbers (one, twenty-one, five hundred) to digits."""
    def hyphen(m: re.Match) -> str:
        t = m.group(1).lower()
        s = m.group(2).lower()
        return str(EN_TENS.get(t, 0) + EN_SMALL.get(s, 0))
    text = EN_TENS_HYPHEN_RE.sub(hyphen, text or "")
    text = EN_HUNDRED_RE.sub(lambda m: str(EN_SMALL[m.group(1).lower()] * 100), text)
    def word(m: re.Match) -> str:
        w = m.group(1).lower()
        if w in EN_SMALL:
            return str(EN_SMALL[w])
        if w in EN_TENS:
            return str(EN_TENS[w])
        return m.group(1)
    return EN_WORD_RE.sub(word, text)

# ---------------------------------------------------------------- Chinese numerals
ZH_DIGITS = {"零": 0, "〇": 0, "一": 1, "二": 2, "兩": 2, "三": 3, "四": 4,
             "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
ZH_UNITS = {"十": 10, "百": 100, "千": 1000}
ZH_NUMERAL_RE = re.compile(
    r"([零〇一二兩三四五六七八九十百千]+)(?="
    r"個?月|年|日|號|時|分|秒|歲|條|款|項|章|倍|成|份|名|人|個|間|星期|小時|元|仙|級|次|天|宗|節|部|段|所|校)"
)

def zh_numeral_to_int(s: str) -> int | None:
    if not s:
        return None
    if s == "十":
        return 10
    total, section, digit = 0, 0, 0
    seen = False
    for ch in s:
        if ch in ZH_DIGITS:
            digit = ZH_DIGITS[ch]
            seen = True
        elif ch in ZH_UNITS:
            unit = ZH_UNITS[ch]
            if digit == 0:
                digit = 1
            section += digit * unit
            digit = 0
            seen = True
        else:
            return None
    if not seen:
        return None
    return total + section + digit

def normalize_zh_numerals(text: str) -> str:
    def repl(m: re.Match) -> str:
        v = zh_numeral_to_int(m.group(1))
        return str(v) if v is not None else m.group(1)
    return ZH_NUMERAL_RE.sub(repl, text or "")

# ---------------------------------------------------------------- enumeration labels
ENUM_LABEL_RE = re.compile(r"\(\s*(?:\d{1,2}[A-Z]{0,2}|[a-zA-Z]|[ivxlcIVXLC]{1,5})\s*\)")
LEADING_SECTION_NO_RE = re.compile(r"^\s*\d+[A-Z]{0,2}\.")

def strip_enumeration_labels(text: str) -> str:
    text = LEADING_SECTION_NO_RE.sub("", text or "")
    return ENUM_LABEL_RE.sub(" ", text)

# ---------------------------------------------------------------- tokenizer
TOKEN_RE = re.compile(r"DATE:\d{4}-\d{2}(?:-\d{2})?|INSTR:\d{4}/\d+|\d+(?:\.\d+)?")

ZH_OR_MORE_UP_RE = re.compile(r"(?<!\d)(\d+)([人日年月間名個所校次份條款項成]?)\s*或\s*\1\2\s*以上")

def normalize_zh_rewrites(text: str) -> str:
    def pct(m: re.Match) -> str:
        v = zh_numeral_to_int(m.group(1))
        return str(v) if v is not None else m.group(0)
    text = ZH_PERCENT_RE.sub(pct, text or "")
    # "100分率" / "100分之" without a following numeral mean "percentage".
    text = re.sub(r"(?:100|百)\s*分(?:率|之(?!\s*[零〇一二兩三四五六七八九十百千]))", "PERCENT", text)
    text = ZH_OR_MORE_RE.sub(lambda m: f"多於{m.group(1)}{m.group(2)}", text)
    # zh "10個或10個以上" corresponds to en "10 or more": keep one number token.
    text = ZH_OR_MORE_UP_RE.sub(lambda m: f"多於{m.group(1)}{m.group(2)}", text)
    # "third party / third person" is written 第三者 / 第三方; use a digit-free token
    # on both sides so it is not counted as the number 3.
    text = text.replace("第三者", "thirdparty").replace("第三方", "thirdparty")
    text = text.replace("第三人", "thirdparty")
    return text

EN_UNIT_EXP_RE = re.compile(r"\b([cmk]?m)2\b")

def normalize_en_units(text: str) -> str:
    """m2 / m3 are squared/cubed metres, not the numeral 2 or 3."""
    return EN_UNIT_EXP_RE.sub(lambda m: m.group(1) + "²", text or "")

def normalize_text(text: str, lang: str) -> str:
    t = strip_editorial_notes(text)
    t = normalize_instrument_refs(t)
    if lang == "zh-Hant":
        t = strip_zh_ascii_gloss(t)
        t = normalize_zh_numerals(t)
        t = normalize_zh_rewrites(t)
        t = normalize_dates(t)
    else:
        t = normalize_dates(t)
        t = normalize_month_words(t)
        t = normalize_en_ordinals(t)
        t = normalize_en_number_words(t)
        t = normalize_en_units(t)
    t = strip_enumeration_labels(t)
    return t

def numeric_tokens(text: str, lang: str) -> Counter:
    return Counter(TOKEN_RE.findall(normalize_text(text, lang)))
