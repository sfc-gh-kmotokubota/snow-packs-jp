"""Regenerate the catalog table in README.md from packs.json.

The table sits between the CATALOG markers; everything else in README.md is hand-written.

    python3 scripts/build_readme.py
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START, END = "<!-- CATALOG:START -->", "<!-- CATALOG:END -->"

# Keep in sync with LABELS in app.js.
LABELS = {
    "Banking": "銀行", "Insurance": "保険", "Capital Markets": "証券・市場", "Wealth Management": "ウェルスマネジメント",
    "Asset Management": "資産運用", "Payments": "決済・カード", "Financial Services": "金融横断",
    "Compliance": "コンプライアンス", "Risk": "リスク管理", "Operations": "業務・オペレーション", "Sales": "営業・マーケティング",
    "Finance": "財務・経理", "Investments": "投資", "Underwriting": "引受審査", "Human Resources": "人事",
    "Claims": "保険金支払", "Advisory": "アドバイザリー",
}


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def row(pack):
    links = [f"[パックを見る]({pack['pagesUrl']})"]
    if pack.get("demoUrl"):
        links.append(f"[試す]({pack['demoUrl']})")
    links.append(f"[リポジトリ]({pack['repoUrl']})")
    name = f"**{cell(pack['title'])}**"
    if pack.get("titleEn"):
        name += f"<br>{cell(pack['titleEn'])}"
    if pack.get("workInProgress"):
        name += "（準備中）"
    industry = f"{LABELS.get(pack['industry'], pack['industry'])}<br>{pack['industry']}"
    function = f"{LABELS.get(pack['function'], pack['function'])}<br>{pack['function']}"
    return f"| {name} — {cell(pack['summary'])} | {industry} | {function} | {' · '.join(links)} |"


def main():
    packs = json.loads((ROOT / "packs.json").read_text())
    table = "\n".join(["| パック | 業種 | 業務領域 | リンク |", "| --- | --- | --- | --- |", *map(row, packs)])
    readme = ROOT / "README.md"
    text = readme.read_text()
    block = f"{START}\n{table}\n\n**全 {len(packs)} パック。**\n{END}"
    text, n = re.subn(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if n != 1:
        raise SystemExit("README.md needs exactly one CATALOG marker pair.")
    readme.write_text(text)
    print(f"README catalog: {len(packs)} rows")


if __name__ == "__main__":
    main()
