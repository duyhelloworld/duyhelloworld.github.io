#!/usr/bin/env python3
"""So trạng thái công khai trên Google Play với trang index.html.

  python3 tools/play-status.py            # in bảng, thoát 1 nếu web lệch Play
  python3 tools/play-status.py --apply    # sửa luôn số phiên bản trên thẻ app đang live
  python3 tools/play-status.py --markdown # in báo cáo markdown (dùng cho GitHub issue)

Chỉ đọc trang Play công khai (không cần khoá). Danh sách app: tools/apps.json.
App mới lên Play mà còn ở khối "Sắp ra mắt" → chỉ BÁO, không tự chuyển (thẻ cần ảnh bìa, tagline, chips).
"""
import json, re, sys, time, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
APPS = json.loads((ROOT / "tools" / "apps.json").read_text(encoding="utf-8"))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"


def play(pkg):
    url = f"https://play.google.com/store/apps/details?id={pkg}&hl=en&gl=US"
    for lan in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
            html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
            m = re.search(r'\[\[\["(\d+(?:\.\d+)+)"\]\]', html)
            return "live", (m.group(1) if m else None)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return "404", None
            err = f"HTTP {e.code}"
        except Exception as e:  # mạng chập chờn
            err = type(e).__name__
        time.sleep(3 * (lan + 1))
    return "error:" + err, None


def web_state(html, pkg, name):
    for card in html.split('<li class="app-card"')[1:]:
        card = card.split('<details class="later"')[0]
        if f"details?id={pkg}" in card:
            m = re.search(r"Latest on Google Play · v([\d.]+)", card)
            return "card", (m.group(1) if m else None)
    later = re.search(r'<ul class="later-list">(.*?)</ul>', html, re.S)
    short = name.split(" / ")[0]
    if later and re.search(r"<h3>\s*" + re.escape(short) + r"\b", later.group(1)):
        return "soon", None
    return "missing", None


def main():
    apply_ = "--apply" in sys.argv
    md = "--markdown" in sys.argv
    html = INDEX.read_text(encoding="utf-8")
    rows, issues = [], []
    for a in APPS:
        st, pv = play(a["pkg"])
        ws, wv = web_state(html, a["pkg"], a["name"])
        note = "ok"
        if st.startswith("error"):
            note = f"không đọc được Play ({st})"
        elif st == "live" and ws == "soon":
            note = f"ĐÃ LÊN PLAY (v{pv}) — chuyển từ 'Sắp ra mắt' thành thẻ đầy đủ"
        elif st == "live" and ws == "card" and pv and wv != pv:
            note = f"LỆCH PHIÊN BẢN: web v{wv} → Play v{pv}"
            if apply_:
                html = html.replace(f"Bản mới nhất trên Google Play · v{wv}\">Latest on Google Play · v{wv}<",
                                    f"Bản mới nhất trên Google Play · v{pv}\">Latest on Google Play · v{pv}<")
                note += " (đã sửa)"
        elif st == "404" and ws == "card":
            note = "THẺ LIVE NHƯNG PLAY 404 — app bị gỡ/ẩn?"
        elif ws == "missing":
            note = "không thấy trên web"
        if note != "ok" and "(đã sửa)" not in note and not note.startswith("không đọc"):
            issues.append((a["name"], note))
        rows.append((a["name"], a["pkg"], st + (f" v{pv}" if pv else ""), ws + (f" v{wv}" if wv else ""), note))
    if apply_:
        INDEX.write_text(html, encoding="utf-8")
    if md:
        print("| App | Play | Web | Ghi chú |\n|---|---|---|---|")
        for n, p, s, w, note in rows:
            print(f"| {n} | {s} | {w} | {note} |")
    else:
        for n, p, s, w, note in rows:
            print(f"{n:28} {s:14} {w:12} {note}")
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
