#!/usr/bin/env python3
"""Builds minimal, animated obsidian-crimson editorial profile SVGs. Run by GitHub Actions."""
import datetime as dt, html, json, re, sys, urllib.request

GH, LC = "pushpender1043", "pushpender_1043"

T = {
    "light": dict(
        bg="#fafafa",
        bg_card="#ffffff",
        bg_elev="#f4f4f5",
        fg="#09090b",
        mu="#52525b",
        ln="#e4e4e7",
        ac="#dc2626",
        ac2="#ef4444",
        ac_dim="rgba(220,38,38,0.08)",
        ac_bd="rgba(220,38,38,0.22)",
        ok="#16a34a",
        warn="#d97706",
        hard="#dc2626",
        gh=["#f1f1f3", "#fecaca", "#f87171", "#dc2626", "#991b1b"],
        lc=["#f1f1f3", "#fde68a", "#fbbf24", "#ea580c", "#b91c1c"],
        tag_bg="#f4f4f5",
        tag_fg="#27272a",
    ),
    "dark": dict(
        bg="#070709",
        bg_card="#0e0e12",
        bg_elev="#141419",
        fg="#f5f5f7",
        mu="#9ca3af",
        ln="#231c1e",
        ac="#ef2c36",
        ac2="#dc2626",
        ac_dim="rgba(239,44,54,0.12)",
        ac_bd="rgba(239,44,54,0.32)",
        ok="#22c55e",
        warn="#f59e0b",
        hard="#ef2c36",
        gh=["#18181f", "#4c1116", "#88151d", "#dc2626", "#ff4d57"],
        lc=["#18181f", "#3f270d", "#7c2d12", "#ea580c", "#ef2c36"],
        tag_bg="#18181f",
        tag_fg="#d4d4d8",
    ),
}

CSS = (
    "text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif}"
    ".cond{font-family:Impact,'Arial Narrow','Franklin Gothic Condensed','Segoe UI',sans-serif}"
    ".u{animation:u .85s cubic-bezier(.22,1,.36,1) both}"
    "@keyframes u{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}"
    ".f{animation:f .55s ease both}@keyframes f{from{opacity:0}to{opacity:1}}"
    ".g{transform-box:fill-box;transform-origin:center;animation:g 1.05s cubic-bezier(.22,1,.36,1) both}"
    "@keyframes g{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
    ".gl{transform-box:fill-box;transform-origin:left center;animation:g 1s cubic-bezier(.22,1,.36,1) both}"
    ".p{animation:p 2.4s ease-in-out infinite}"
    "@keyframes p{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.4;transform:scale(.86)}}"
    ".sh{animation:sh 5s linear infinite}"
    "@keyframes sh{0%{transform:translateX(-200px)}100%{transform:translateX(1100px)}}"
    "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
)

PROJECTS = [
    ("evalynx", "01", "Evalynx", "Smart exam platform with AI questions", "and on-device proctoring.", ["AI", "Proctoring"]),
    ("lexi", "02", "Lexi", "AI companion with multilingual chat,", "voice calls and habit tracking.", ["AI", "Voice"]),
    ("agrotech", "03", "AgroTech", "Smart farming with crop disease", "detection and mandi prices.", ["Vision AI", "AgriTech"]),
    ("growtix", "04", "Growtix", "AI coding practice with code editor,", "smart hints and ranking.", ["Editor", "AI Hints"]),
    ("chitchat", "05", "ChitChat", "Real-time messaging with audio", "and video calls.", ["WebRTC", "Socket.IO"]),
]

def esc(s):
    return html.escape(str(s), quote=True)

def tx(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'

def save(name, w, h, body_fn):
    for mode, c in T.items():
        with open(f"assets/{name}-{mode}.svg", "w", encoding="utf-8") as f:
            f.write(
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
                f'<style>{CSS}</style>{body_fn(c)}</svg>'
            )

def divider():
    def body(c):
        return (
            f'<defs><linearGradient id="dl" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0"/>'
            f'<stop offset="25%" stop-color="{c["ac"]}" stop-opacity="0.55"/>'
            f'<stop offset="75%" stop-color="{c["ac2"]}" stop-opacity="0.55"/>'
            f'<stop offset="100%" stop-color="{c["ac"]}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="ds" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0"/>'
            f'<stop offset="50%" stop-color="{c["ac"]}" stop-opacity="1"/>'
            f'<stop offset="100%" stop-color="{c["ac"]}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="dc"><rect width="900" height="8"/></clipPath></defs>'
            f'<g clip-path="url(#dc)">'
            f'<rect x="0" y="3.5" width="900" height="1" fill="url(#dl)"/>'
            f'<rect class="sh" x="0" y="3" width="160" height="2" rx="1" fill="url(#ds)"/>'
            f'</g>'
        )
    save("divider", 900, 8, body)

def project_cards():
    for slug, num, name, l1, l2, tags in PROJECTS:
        def make_body(c, num=num, name=name, l1=l1, l2=l2, tags=tags):
            pills = ""
            px = 22
            for tg in tags:
                w = max(56, int(len(tg) * 7.2 + 20))
                pills += (
                    f'<rect x="{px}" y="138" width="{w}" height="21" rx="4" fill="{c["tag_bg"]}" stroke="{c["ln"]}"/>'
                    + tx(px + w / 2, 152, tg.upper(), 9.5, c["tag_fg"], 600, "middle", 'letter-spacing="0.6"')
                )
                px += w + 8
            return (
                f'<defs><linearGradient id="pcg{num}" x1="0%" y1="0%" x2="100%" y2="100%">'
                f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0.10"/>'
                f'<stop offset="100%" stop-color="{c["bg_card"]}" stop-opacity="0"/></linearGradient>'
                f'<clipPath id="pc{num}"><rect x=".5" y=".5" width="287" height="179" rx="10"/></clipPath></defs>'
                f'<g clip-path="url(#pc{num})">'
                f'<rect width="288" height="180" fill="{c["bg_card"]}"/>'
                f'<rect width="288" height="180" fill="url(#pcg{num})"/>'
                f'<rect x="0" y="0" width="288" height="2.5" fill="{c["ac"]}"/>'
                + tx(22, 42, num, 26, c["ac"], 700, "start", 'class="cond" letter-spacing="0.5"')
                + tx(266, 36, "LIVE ↗", 10, c["mu"], 700, "end", 'letter-spacing="1"')
                + f'<line x1="22" y1="56" x2="266" y2="56" stroke="{c["ln"]}"/>'
                + tx(22, 86, name.upper(), 23, c["fg"], 700, "start", 'letter-spacing="0.4"')
                + tx(22, 108, l1, 12.2, c["mu"], 400)
                + tx(22, 125, l2, 12.2, c["mu"], 400)
                + pills
                + tx(266, 154, "→", 18, c["ac"], 700, "end")
                + f'</g>'
                f'<rect x=".5" y=".5" width="287" height="179" rx="10" fill="none" stroke="{c["ln"]}"/>'
            )
        save(f"project-{slug}", 288, 180, make_body)

def achievements_banner():
    def body(c):
        return (
            f'<defs>'
            f'<linearGradient id="ag" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0.16"/>'
            f'<stop offset="100%" stop-color="{c["bg_card"]}" stop-opacity="0"/></linearGradient>'
            f'</defs>'
            f'<g class="u">'
            f'<rect x=".5" y=".5" width="439" height="111" rx="12" fill="{c["bg_card"]}" stroke="{c["ln"]}"/>'
            f'<rect x="1" y="1" width="438" height="110" rx="11.5" fill="url(#ag)"/>'
            f'<rect x="0" y="20" width="3" height="72" rx="1.5" fill="{c["ac"]}"/>'
            + tx(32, 69, "01", 34, c["ac"], 700, "start", 'class="cond"')
            + f'<line x1="86" y1="26" x2="86" y2="86" stroke="{c["ln"]}"/>'
            + tx(106, 40, "1ST POSITION  ·  WINNER", 10.5, c["ac"], 700, "start", 'letter-spacing="1.4"')
            + tx(106, 67, "HACKFORGE 2.0", 22, c["fg"], 700, "start", 'letter-spacing="0.4"')
            + tx(106, 88, "24-hour hackathon", 12.5, c["mu"], 400)
            + f'</g>'
            f'<g class="u" style="animation-delay:.12s">'
            f'<rect x="460.5" y=".5" width="439" height="111" rx="12" fill="{c["bg_card"]}" stroke="{c["ln"]}"/>'
            f'<rect x="461" y="1" width="438" height="110" rx="11.5" fill="url(#ag)"/>'
            f'<rect x="460" y="20" width="3" height="72" rx="1.5" fill="{c["ac"]}"/>'
            + tx(492, 69, "02", 34, c["ac"], 700, "start", 'class="cond"')
            + f'<line x1="546" y1="26" x2="546" y2="86" stroke="{c["ln"]}"/>'
            + tx(566, 40, "1ST RUNNER-UP", 10.5, c["ac"], 700, "start", 'letter-spacing="1.4"')
            + tx(566, 67, "NEXHACK 2.0", 22, c["fg"], 700, "start", 'letter-spacing="0.4"')
            + tx(566, 88, "24-hour national level hackathon", 12.5, c["mu"], 400)
            + f'</g>'
        )
    save("achievements", 900, 112, body)

def spotlight_section():
    """Two-column editorial Education & Quote panel matching the reference image."""
    def body(c):
        return (
            f'<defs>'
            f'<linearGradient id="qb" x1="0%" y1="0%" x2="100%" y2="100%">'
            f'<stop offset="0%" stop-color="#991b1b"/>'
            f'<stop offset="55%" stop-color="#dc2626"/>'
            f'<stop offset="100%" stop-color="#450a0a"/></linearGradient>'
            f'</defs>'
            # Left column: Education & Quick Highlights
            f'<g class="u">'
            f'<rect x=".5" y=".5" width="569" height="229" rx="12" fill="{c["bg_card"]}" stroke="{c["ln"]}"/>'
            + tx(28, 38, "EDUCATION & FOCUS", 13, c["fg"], 700, "start", 'letter-spacing="1.2"')
            + f'<line x1="28" y1="52" x2="542" y2="52" stroke="{c["ln"]}"/>'
            + tx(28, 86, "B.Tech in Computer Science & Engineering", 17, c["fg"], 700)
            + tx(542, 86, "2023 – 2027", 12, c["ac"], 700, "end")
            + tx(28, 108, "Geeta University  ·  Full-Stack & Generative AI", 13, c["mu"], 400)
            + f'<line x1="28" y1="128" x2="542" y2="128" stroke="{c["ln"]}"/>'
            # Mini workflow row matching reference "WORK PROCESS"
            + tx(28, 156, "HOW I BUILD", 10.5, c["ac"], 700, "start", 'letter-spacing="1.4"')
            + tx(28, 186, "01", 15, c["ac"], 700, "start", 'class="cond"')
            + tx(52, 185, "DISCOVER", 11.5, c["fg"], 700, "start", 'letter-spacing="0.6"')
            + tx(160, 186, "02", 15, c["ac"], 700, "start", 'class="cond"')
            + tx(184, 185, "ARCHITECT", 11.5, c["fg"], 700, "start", 'letter-spacing="0.6"')
            + tx(300, 186, "03", 15, c["ac"], 700, "start", 'class="cond"')
            + tx(324, 185, "BUILD + AI", 11.5, c["fg"], 700, "start", 'letter-spacing="0.6"')
            + tx(438, 186, "04", 15, c["ac"], 700, "start", 'class="cond"')
            + tx(462, 185, "SHIP", 11.5, c["fg"], 700, "start", 'letter-spacing="0.6"')
            + tx(28, 206, "Simple UX first · Clean architecture · Fast iteration · Real impact", 12, c["mu"], 400)
            + f'</g>'
            # Right column: Crimson Quote Card (signature reference element!)
            f'<g class="u" style="animation-delay:.12s">'
            f'<rect x="590" y="0" width="310" height="230" rx="12" fill="url(#qb)"/>'
            + tx(618, 60, "“", 68, "rgba(255,255,255,0.45)", 700)
            + tx(618, 96, "I build web apps that", 18, "#ffffff", 600)
            + tx(618, 122, "are simple to use,", 18, "#ffffff", 600)
            + tx(618, 148, "with AI where it helps.", 18, "#fecaca", 600)
            + f'<line x1="618" y1="174" x2="668" y2="174" stroke="rgba(255,255,255,0.5)" stroke-width="1.5"/>'
            + tx(618, 200, "— Pushpender Mishra", 13.5, "rgba(255,255,255,0.88)", 600)
            + f'</g>'
        )
    save("spotlight", 900, 230, body)

def card(name, title, big, big_label, stats, weeks, footer, palette_key, today, breakdown=None):
    h = 338 if breakdown else 318
    def body(c):
        pal = c[palette_key]
        b = (
            f'<defs>'
            f'<linearGradient id="top{name}" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["ac"]}"/><stop offset="100%" stop-color="#991b1b"/></linearGradient>'
            f'<clipPath id="cc{name}"><rect x=".5" y=".5" width="899" height="{h - 1}" rx="14"/></clipPath>'
            f'</defs>'
            f'<g clip-path="url(#cc{name})">'
            f'<rect width="900" height="{h}" fill="{c["bg_card"]}"/>'
            f'<rect x="0" y="0" width="900" height="3" fill="url(#top{name})"/>'
            f'<circle cx="46" cy="40" r="4.5" fill="{c["ac"]}" class="p" style="transform-box:fill-box;transform-origin:center"/>'
            + tx(60, 45, title.upper(), 14.5, c["fg"], 700, "start", 'letter-spacing="1.2"')
            + tx(866, 45, footer, 12, c["ac"], 600, "end")
            + f'<g class="u">'
            + tx(34, 114, big, 52, c["ac"], 700, extra='class="cond" letter-spacing="0.5"')
            + tx(36, 139, big_label, 12.5, c["mu"], 400)
            + f'</g>'
        )
        for i, (val, lab) in enumerate(stats):
            x = 345 + i * 182
            b += (
                f'<line x1="{x - 24}" y1="78" x2="{x - 24}" y2="140" stroke="{c["ln"]}"/>'
                f'<g class="u" style="animation-delay:{.08 * (i + 1):.2f}s">'
                + tx(x, 112, val, 30, c["fg"], 700)
                + tx(x, 138, lab, 12, c["mu"], 400)
                + f'</g>'
            )

        grid_top = 186
        if breakdown:
            easy, med, hard = breakdown
            tot = max(1, easy + med + hard)
            bw = 832
            we = bw * easy / tot
            wm = bw * med / tot
            wh = bw - we - wm
            b += (
                f'<rect x="34" y="156" width="{bw}" height="7" rx="3.5" fill="{c["tag_bg"]}"/>'
                f'<rect class="gl" x="34" y="156" width="{we:.1f}" height="7" rx="3.5" fill="{c["ok"]}"/>'
                f'<rect class="gl" style="animation-delay:.12s" x="{34 + we:.1f}" y="156" width="{wm:.1f}" height="7" fill="{c["warn"]}"/>'
                f'<rect class="gl" style="animation-delay:.24s" x="{34 + we + wm:.1f}" y="156" width="{wh:.1f}" height="7" rx="3.5" fill="{c["ac"]}"/>'
            )
            grid_top = 200
        else:
            b += f'<line x1="34" y1="164" x2="866" y2="164" stroke="{c["ln"]}"/>'

        start = today - dt.timedelta((today.weekday() + 1) % 7 + 364)
        last_m = None
        for i in range(53):
            col_date = start + dt.timedelta(i * 7)
            if col_date.month != last_m and col_date.day <= 14:
                b += tx(34 + i * 15.75, grid_top - 6, col_date.strftime("%b"), 10, c["mu"], 500)
                last_m = col_date.month

        for i, col in enumerate(weeks[-53:]):
            b += f'<g class="f" style="animation-delay:{i * .014:.3f}s">' + "".join(
                f'<rect x="{34 + i * 15.75:.1f}" y="{grid_top + r * 15}" width="12" height="12" rx="2.5" fill="{pal[lv]}"/>'
                for r, lv in enumerate(col) if lv is not None
            ) + '</g>'

        ly = grid_top + 7 * 15 + 12
        b += tx(746, ly + 9, "Less", 10, c["mu"], 500, "end")
        for idx, col_hex in enumerate(pal):
            b += f'<rect x="{754 + idx * 16}" y="{ly}" width="11" height="11" rx="2" fill="{col_hex}"/>'
        b += tx(840, ly + 9, "More", 10, c["mu"], 500, "start")
        b += f'</g><rect x=".5" y=".5" width="899" height="{h - 1}" rx="14" fill="none" stroke="{c["ln"]}"/>'
        return b
    save(name, 900, h, body)

def get(url, data=None):
    req = urllib.request.Request(
        url, data, {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json", "Referer": "https://leetcode.com"}
    )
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
    card(
        "github", "GitHub Activity", total.group(1), "contributions in the last year",
        [(cur, "current streak"), (best, "longest streak"), (len(active), "active days")],
        grid(levels, today), f"@{GH}", "gh", today,
    )

def leetcode(today):
    def q(query, **v):
        return json.loads(get("https://leetcode.com/graphql", json.dumps({"query": query, "variables": v}).encode()))["data"]
    u = q(
        "query($u:String!){matchedUser(username:$u){submitStats:submitStatsGlobal{acSubmissionNum{difficulty count}}}}",
        u=LC,
    )["matchedUser"]
    solved = {x["difficulty"]: x["count"] for x in u["submitStats"]["acSubmissionNum"]}
    days = {}
    for y in (today.year - 1, today.year):
        cal = q(
            "query($u:String!,$y:Int){matchedUser(username:$u){userCalendar(year:$y){submissionCalendar}}}",
            u=LC, y=y,
        )
        for ts, n in json.loads(cal["matchedUser"]["userCalendar"]["submissionCalendar"] or "{}").items():
            days[dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).date()] = n
    cur, best = streaks(set(days), today)
    card(
        "leetcode", "LeetCode Activity", solved["All"],
        f'solved · {solved["Easy"]} easy · {solved["Medium"]} medium · {solved["Hard"]} hard',
        [(cur, "current streak"), (best, "longest streak"), (len(days), "active days · 2 years")],
        grid({d: 1 if n == 1 else 2 if n <= 3 else 3 if n <= 6 else 4 for d, n in days.items()}, today),
        LC, "lc", today,
        breakdown=(solved["Easy"], solved["Medium"], solved["Hard"]),
    )

if __name__ == "__main__":
    today = dt.datetime.now(dt.timezone.utc).date()
    divider()
    project_cards()
    achievements_banner()
    spotlight_section()
    failed = False
    for fn in (github, leetcode):  # a failed source keeps its previous card
        try:
            fn(today)
        except Exception as e:
            print(fn.__name__, "failed:", e, file=sys.stderr)
            failed = True
    sys.exit(1 if failed else 0)
