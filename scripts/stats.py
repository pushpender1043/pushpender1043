#!/usr/bin/env python3
"""Builds the profile cards (light + dark). Run by GitHub Actions; uses only public data."""
import datetime as dt, json, re, sys, urllib.request

GH, LC = "pushpender1043", "pushpender_1043"
T = {"light": dict(fg="#1d1d1f", mu="#6e6e73", ln="#d2d2d7", bg="#ffffff", e=["#ebedf0", "#c6ecd0", "#8fdba3", "#4cc26e", "#248a46"], ac="#0071e3"),
     "dark":  dict(fg="#f5f5f7", mu="#98989d", ln="#30363d", bg="#0d1117", e=["#1c2128", "#143d25", "#1f6a3a", "#33a156", "#5fd381"], ac="#2997ff")}
CSS = ("text{font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Helvetica,Arial,sans-serif}"
       ".u{animation:u .9s cubic-bezier(.2,.7,.2,1) both}@keyframes u{from{opacity:0;transform:translateY(10px)}}"
       ".f{animation:f .6s ease both}@keyframes f{from{opacity:0}}"
       ".g{transform-box:fill-box;transform-origin:center;animation:g 1.4s cubic-bezier(.2,.7,.2,1) both}@keyframes g{from{transform:scaleX(0)}}"
       "@media(prefers-reduced-motion:reduce){*{animation:none!important}}")

def tx(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{s}</text>'

def save(name, h, body_fn):
    for mode, c in T.items():
        with open(f"assets/{name}-{mode}.svg", "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}"><style>{CSS}</style>{body_fn(c)}</svg>')

def hero():
    save("hero", 270, lambda c: (
        '<g class="u">' + tx(450, 95, "Pushpender Mishra", 62, c["fg"], 600, "middle", 'letter-spacing="-2"') + '</g>'
        '<g class="u" style="animation-delay:.15s">' + tx(450, 145, "Full-Stack Developer", 28, c["mu"], 400, "middle") + '</g>'
        f'<rect class="g" x="420" y="170" width="60" height="3" rx="1.5" fill="{c["ac"]}" style="animation-delay:.3s"/>'
        '<g class="u" style="animation-delay:.4s">' + tx(450, 218, "I build web apps that are simple to use, with AI where it helps.", 19, c["fg"], 400, "middle")
        + tx(450, 250, "B.Tech CSE · Geeta University · 2027", 15, c["mu"], 400, "middle") + '</g>'))

def card(name, title, big, big_label, stats, weeks, footer):
    def body(c):
        b = f'<rect x=".5" y=".5" width="899" height="299" rx="18" fill="{c["bg"]}" stroke="{c["ln"]}"/>'
        b += tx(34, 46, title, 17, c["fg"], 600) + tx(866, 46, footer, 13, c["mu"], 400, "end")
        b += '<g class="u">' + tx(34, 116, big, 52, c["fg"], 600, extra='letter-spacing="-1.5"') + tx(36, 142, big_label, 14, c["mu"]) + '</g>'
        for i, (val, lab) in enumerate(stats):
            x = 330 + i * 190
            b += f'<g class="u" style="animation-delay:{.1 * (i + 1):.1f}s">' + tx(x, 112, val, 30, c["fg"], 600) + tx(x, 140, lab, 13, c["mu"]) + '</g>'
        b += f'<line x1="34" y1="168" x2="866" y2="168" stroke="{c["ln"]}"/>'
        for i, col in enumerate(weeks[-53:]):
            b += f'<g class="f" style="animation-delay:{i * .018:.2f}s">' + "".join(
                f'<rect x="{34 + i * 15.75:.1f}" y="{182 + r * 15}" width="12" height="12" rx="3" fill="{c["e"][lv]}"/>'
                for r, lv in enumerate(col) if lv is not None) + '</g>'
        return b
    save(name, 300, body)

def get(url, data=None):
    req = urllib.request.Request(url, data, {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json", "Referer": "https://leetcode.com"})
    return urllib.request.urlopen(req, timeout=30).read().decode()

def streaks(active, today):
    d, cur = (today if today in active else today - dt.timedelta(1)), 0
    while d in active:
        cur, d = cur + 1, d - dt.timedelta(1)
    best = run = 0
    prev = None
    for x in sorted(active):
        run = run + 1 if prev and (x - prev).days == 1 else 1
        best, prev = max(best, run), x
    return cur, best

def grid(levels, today):
    start = today - dt.timedelta((today.weekday() + 1) % 7 + 364)
    return [[levels.get(d, 0) if d <= today else None for d in (start + dt.timedelta(w * 7 + r) for r in range(7))] for w in range(53)]

def github(today):
    page = get(f"https://github.com/users/{GH}/contributions")
    levels = {}
    for tag in re.findall(r"<td[^>]*data-date[^>]*>", page):
        d = dt.date.fromisoformat(re.search(r'data-date="([^"]+)"', tag).group(1))
        levels[d] = int(re.search(r'data-level="(\d)"', tag).group(1))
    total = re.search(r"([\d,]+)\s+contributions?\s+in", page)
    if not levels or not total:
        raise RuntimeError("GitHub page format changed")
    active = {d for d, v in levels.items() if v}
    cur, best = streaks(active, today)
    card("github", "GitHub", total.group(1), "contributions in the last year",
         [(cur, "current streak"), (best, "longest streak"), (len(active), "active days")], grid(levels, today), "@" + GH)

def leetcode(today):
    def q(query, **v):
        return json.loads(get("https://leetcode.com/graphql", json.dumps({"query": query, "variables": v}).encode()))["data"]
    u = q("query($u:String!){matchedUser(username:$u){submitStats:submitStatsGlobal{acSubmissionNum{difficulty count}}}}", u=LC)["matchedUser"]
    solved = {x["difficulty"]: x["count"] for x in u["submitStats"]["acSubmissionNum"]}
    days = {}
    for y in (today.year - 1, today.year):
        cal = q("query($u:String!,$y:Int){matchedUser(username:$u){userCalendar(year:$y){submissionCalendar}}}", u=LC, y=y)
        for ts, n in json.loads(cal["matchedUser"]["userCalendar"]["submissionCalendar"] or "{}").items():
            days[dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).date()] = n
    cur, best = streaks(set(days), today)
    card("leetcode", "LeetCode", solved["All"], f'solved · {solved["Easy"]} easy · {solved["Medium"]} medium · {solved["Hard"]} hard',
         [(cur, "current streak"), (best, "longest streak"), (len(days), "active days · 2 years")],
         grid({d: 1 if n == 1 else 2 if n <= 3 else 3 if n <= 6 else 4 for d, n in days.items()}, today), LC)

if __name__ == "__main__":
    today = dt.datetime.now(dt.timezone.utc).date()
    hero()
    failed = False
    for fn in (github, leetcode):   # a failed source keeps its previous card
        try:
            fn(today)
        except Exception as e:
            print(fn.__name__, "failed:", e, file=sys.stderr); failed = True
    sys.exit(1 if failed else 0)
