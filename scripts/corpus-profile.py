#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""外部超长文本的体量体检（纯标准库）。

用法：python3 corpus-profile.py <文件> [--era 永嘉] [--top 15]
输出：字节/字符/行/非空行/正文行、严格唯一率、归一唯一率、最大骨架聚类、
      undefined 类模板 bug 计数、高频重复行、年号分布。
"""
import argparse
import collections
import re

CN = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
      "六": 6, "七": 7, "八": 8, "九": 9}


def cn2int(s):
    """中文数字 → int（支持 十/十二/二十/八十八）。认不出返回 None。"""
    if not s:
        return None
    if s.startswith("十"):
        return 10 + (CN.get(s[1], 0) if len(s) > 1 else 0)
    if "十" in s:
        a, _, b = s.partition("十")
        return CN.get(a, 0) * 10 + (CN.get(b, 0) if b else 0)
    return CN.get(s[0])


def norm(s):
    """归一：去槽位括号与空白、数字折成 #、去标点。算「是不是真的不一样」。"""
    s = re.sub(r"[〔〕【】\s]", "", s)
    s = re.sub(r"[\d一二三四五六七八九十百千万两]+", "#", s)
    s = re.sub(r"[，。、；：！？“”‘’（）《》…—·]", "", s)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--era", default=None, help="年号，用于年份分布（如 永嘉）；不给则跳过该段")
    ap.add_argument("--top", type=int, default=15)
    a = ap.parse_args()

    data = open(a.path, "rb").read()
    raw = data.decode("utf-8", "replace")
    lines = raw.split("\n")
    nonempty = [l.strip() for l in lines if l.strip()]
    body = [l for l in nonempty if not l.startswith(("=", "卷", "附", "#"))]
    uniq = set(body)

    print(f"字节: {len(data):,}  字符: {len(raw):,}  行: {len(lines):,}")
    print(f"非空行: {len(nonempty):,}  正文行: {len(body):,}  (跳过分隔/卷首行)")
    print(f"严格唯一: {len(uniq):,}  ({100 * len(uniq) / max(1, len(body)):.2f}%)")

    u2 = {norm(x) for x in uniq}
    print(f"归一唯一(去标点/数字折#): {len(u2):,}  再降 {100 * (1 - len(u2) / max(1, len(uniq))):.1f}%")

    sk = collections.Counter(norm(x) for x in uniq)
    if sk:
        k, n = sk.most_common(1)[0]
        print(f"最大单骨架聚类: {n:,} 条唯一句共用同一骨架   例: {k[:40]}")

    for kw in ("undefined", "None", "null", "nan"):
        m = raw.count(kw)
        if m:
            print(f"模板残留 {kw}: {m:,}")

    print(f"\n高频重复行 top{a.top}:")
    for s, n in collections.Counter(body).most_common(a.top):
        print(f"{n:>8,} | {s[:60]}")

    if a.era:
        yr = collections.Counter()
        pat = re.compile(re.escape(a.era) + r"([一二三四五六七八九十]+)年")
        for l in body:
            m = pat.search(l)
            if m:
                v = cn2int(m.group(1))
                if v is not None:
                    yr[v] += 1
        if yr:
            ks = sorted(yr)
            print(f"\n{a.era}年号行: {sum(yr.values()):,} 条   范围 {ks[0]}-{ks[-1]}（{len(ks)} 个年份）")
            top5 = sorted(yr, key=lambda x: -yr[x])[:5]
            print("每年条数 top5:", [(k, yr[k]) for k in top5])


if __name__ == "__main__":
    main()
