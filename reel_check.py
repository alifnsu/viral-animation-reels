"""Check an animated reel plan, or rank reels by views against followers.

python3 reel_check.py plan plan.json
python3 reel_check.py rank reels.csv
"""
import csv
import json
import sys


def number(text):
    text = str(text).strip().upper().replace(",", "")
    scale = {"K": 1e3, "M": 1e6, "B": 1e9}.get(text[-1:], 1)
    return float(text[:-1] if scale > 1 else text) * scale


def at_most(value, limit):
    return None if value is None else value <= limit


def check(p):
    length, asks = p.get("length_s"), p.get("asks_at_s")
    if asks is None or length is None:
        ask_ok = None
    else:
        ask_ok = bool(asks) and all(length - 5 <= a <= length for a in asks)
    figures = bool(p.get("threat")) and bool(p.get("small_figure"))
    seen = at_most(p.get("both_visible_at_s"), 1)
    return [
        ("Big threat beside a small figure", figures, "Name one huge threat and one small, gentle figure."),
        ("Both visible by second 1", seen if figures else False, "Move that picture to the very first frame."),
        ("Clear with the sound off", p.get("clear_without_sound"), "Let the picture tell it before any line is spoken."),
        ("Simple first 3 seconds", at_most(p.get("things_to_understand_in_first_3s"), 2), "Cut it to two things to understand."),
        ("Someone to feel for by second 3", at_most(p.get("feel_for_someone_by_s"), 3), "Show a face, fear or guilt sooner."),
        ("Open question by second 5", at_most(p.get("question_raised_by_s"), 5) if p.get("open_question") else False, "Raise one question the viewer needs answered."),
        ("One turn", bool(p.get("turn")), "Add one surprise about the threat or the small figure."),
        ("60 seconds or less", at_most(length, 60), "Trim it. 45 seconds was the middle value."),
        ("Ends on an open question", p.get("ends_on_open_question"), "Stop at the most open moment."),
        ("Asks only in the last 5 seconds", ask_ok, "Keep every ask on the closing card."),
        ("Makes sense alone", p.get("stands_alone"), "A stranger may see this episode first."),
    ]


def plan(path):
    with open(path, encoding="utf-8") as f:
        p = json.load(f)
    results = check(p)
    print(p.get("title", "Plan"))
    for name, ok, fix in results:
        mark = "YES" if ok else ("???" if ok is None else "NO ")
        print(f"  {mark}  {name}" + ("" if ok else f": {fix}"))
    good = sum(1 for _, ok, _ in results if ok)
    unknown = sum(1 for _, ok, _ in results if ok is None)
    print(f"{good} of {len(results)} patterns present, {unknown} not stated. A checklist, not a forecast.")


def rank(path):
    rows, skipped = [], 0
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            try:
                views, followers = number(r["views"]), number(r["followers"])
                rows.append((views / followers, views, followers, r))
            except (KeyError, ValueError, ZeroDivisionError):
                skipped += 1
    rows.sort(key=lambda x: x[0], reverse=True)
    for i, (times, views, followers, r) in enumerate(rows, 1):
        print(f"{i:>3}. {times:>7,.1f}x  {views:>12,.0f} views  {followers:>10,.0f} followers  "
              f"{r.get('account') or ''}  {r.get('first_3_seconds') or ''}  {r.get('link') or ''}".rstrip())
    print(f"{len(rows)} ranked, {skipped} skipped for missing or unreadable numbers.")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("plan", "rank"):
        sys.exit(__doc__)
    {"plan": plan, "rank": rank}[sys.argv[1]](sys.argv[2])
