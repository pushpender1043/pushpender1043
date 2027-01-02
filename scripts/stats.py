#!/usr/bin/env python3
"""Builds minimal, animated profile SVGs (light + dark). Run by GitHub Actions; uses only public data."""
import datetime as dt, html, json, re, sys, urllib.request

GH, LC = "pushpender1043", "pushpender_1043"

T = {
    "light": dict(
        bg="#f8fafc",
        bg_card="#ffffff",
        fg="#0f172a",
        mu="#64748b",
        ln="#e2e8f0",
        dot="#cbd5e1",
        ac="#4f46e5",
        ac2="#0284c7",
        ok="#10b981",
        warn="#d97706",
        hard="#e11d48",
        pill_bg="#eef2ff",
        pill_bd="#c7d2fe",
        pill_fg="#4338ca",
        aura1="rgba(79,70,229,0.10)",
        aura2="rgba(2,132,199,0.08)",
        gh=["#eef2f6", "#a7f3d0", "#34d399", "#059669", "#047857"],
        lc=["#eef2f6", "#fde68a", "#fbbf24", "#d97706", "#b45309"],
        tag_bg="#f1f5f9",
        tag_fg="#334155",
    ),
    "dark": dict(
        bg="#0d1117",
        bg_card="#111622",
        fg="#f0f3f9",
        mu="#8b95a7",
        ln="#232a3b",
        dot="#243044",
        ac="#818cf8",
        ac2="#38bdf8",
        ok="#34d399",
        warn="#fbbf24",
        hard="#fb7185",
        pill_bg="rgba(129,140,248,0.12)",
        pill_bd="rgba(129,140,248,0.28)",
        pill_fg="#a5b4fc",
        aura1="rgba(129,140,248,0.18)",
        aura2="rgba(56,189,248,0.14)",
        gh=["#192130", "#0f3d2e", "#166534", "#10b981", "#34d399"],
        lc=["#192130", "#452f0a", "#78350f", "#d97706", "#fbbf24"],
        tag_bg="#182030",
        tag_fg="#cbd5e1",
    ),
}

CSS = (
    "text{font-family:-apple-system,BlinkMacSystemFont,'Inter','SF Pro Display','Segoe UI',Helvetica,Arial,sans-serif}"
    ".u{animation:u .85s cubic-bezier(.22,1,.36,1) both}"
    "@keyframes u{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}"
    ".f{animation:f .55s ease both}@keyframes f{from{opacity:0}to{opacity:1}}"
    ".g{transform-box:fill-box;transform-origin:center;animation:g 1.1s cubic-bezier(.22,1,.36,1) both}"
    "@keyframes g{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
    ".gl{transform-box:fill-box;transform-origin:left center;animation:g 1s cubic-bezier(.22,1,.36,1) both}"
    ".p{animation:p 2.4s ease-in-out infinite}"
    "@keyframes p{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.45;transform:scale(.88)}}"
    ".br{animation:br 7s ease-in-out infinite}"
    "@keyframes br{0%,100%{opacity:.75}50%{opacity:1}}"
    ".sh{animation:sh 5.5s linear infinite}"
    "@keyframes sh{0%{transform:translateX(-220px)}100%{transform:translateX(1120px)}}"
    ".b{animation:b 4.5s ease-in-out infinite}"
    "@keyframes b{0%,100%{opacity:.55}50%{opacity:1}}"
    "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
)

PROJECTS = [
    ("evalynx", "01", "Evalynx", "Smart exam platform with AI questions", "and on-device proctoring.", ["AI", "Proctoring", "Exam"], "ac"),
    ("lexi", "02", "Lexi", "AI companion with multilingual chat,", "voice calls and habit tracking.", ["AI", "Voice", "Multilingual"], "ac2"),
    ("agrotech", "03", "AgroTech", "Smart farming with crop disease", "detection and live mandi prices.", ["Vision AI", "AgriTech"], "ok"),
    ("growtix", "04", "Growtix", "AI coding practice with a code editor,", "smart hints and live ranking.", ["Editor", "AI Hints", "Ranks"], "warn"),
    ("chitchat", "05", "ChitChat", "Real-time messaging with low-latency", "audio and video calls.", ["WebRTC", "Socket.IO"], "ac"),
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

def hero():
    def body(c):
        return (
            f'<defs>'
            f'<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<circle cx="1.5" cy="1.5" r="1" fill="{c["dot"]}" opacity="0.55"/></pattern>'
            f'<radialGradient id="a1" cx="28%" cy="20%" r="55%">'
            f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0.18"/>'
            f'<stop offset="100%" stop-color="{c["ac"]}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="a2" cx="76%" cy="85%" r="55%">'
            f'<stop offset="0%" stop-color="{c["ac2"]}" stop-opacity="0.16"/>'
            f'<stop offset="100%" stop-color="{c["ac2"]}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="nameG" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["fg"]}"/>'
            f'<stop offset="55%" stop-color="{c["ac"]}"/>'
            f'<stop offset="100%" stop-color="{c["ac2"]}"/></linearGradient>'
            f'<linearGradient id="barG" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["ac"]}"/>'
            f'<stop offset="100%" stop-color="{c["ac2"]}"/></linearGradient>'
            f'<linearGradient id="shine" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0"/>'
            f'<stop offset="50%" stop-color="{c["ac2"]}" stop-opacity="0.85"/>'
            f'<stop offset="100%" stop-color="{c["ac"]}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="hc"><rect x=".5" y=".5" width="899" height="311" rx="20"/></clipPath>'
            f'</defs>'
            f'<g clip-path="url(#hc)">'
            f'<rect width="900" height="312" fill="{c["bg_card"]}"/>'
            f'<rect width="900" height="312" fill="url(#dots)"/>'
            f'<rect class="br" width="900" height="312" fill="url(#a1)"/>'
            f'<rect class="br" style="animation-delay:-3.5s" width="900" height="312" fill="url(#a2)"/>'
            f'<rect class="sh" x="0" y="0" width="220" height="2.5" fill="url(#shine)"/>'
            f'<g class="u">'
            f'<rect x="336" y="34" width="228" height="28" rx="14" fill="{c["pill_bg"]}" stroke="{c["pill_bd"]}"/>'
            f'<circle class="p" style="transform-box:fill-box;transform-origin:center" cx="354" cy="48" r="3.8" fill="{c["ok"]}"/>'
            + tx(456, 52.5, "Full-Stack & AI Developer", 12, c["pill_fg"], 600, "middle", 'letter-spacing="0.2"')
            + f'</g>'
            f'<g class="u" style="animation-delay:.12s">'
            + tx(450, 134, "Pushpender Mishra", 58, "url(#nameG)", 700, "middle", 'letter-spacing="-2"')
            + f'</g>'
            f'<rect class="g" x="380" y="158" width="140" height="3" rx="1.5" fill="url(#barG)" style="animation-delay:.28s"/>'
            f'<g class="u" style="animation-delay:.36s">'
            + tx(450, 204, "I build web apps that are simple to use, with AI where it helps.", 18.5, c["fg"], 400, "middle")
            + f'</g>'
            f'<g class="u" style="animation-delay:.48s">'
            + tx(450, 240, "B.Tech CSE  ·  Geeta University  ·  Class of 2027", 13.5, c["mu"], 500, "middle", 'letter-spacing="0.3"')
            + f'<line x1="250" y1="264" x2="650" y2="264" stroke="{c["ln"]}" stroke-width="1"/>'
            + tx(450, 286, "Web Apps  ·  Real-Time Systems  ·  Generative AI", 11.5, c["mu"], 400, "middle", 'letter-spacing="1.2"')
            + f'</g></g>'
            f'<rect x=".5" y=".5" width="899" height="311" rx="20" fill="none" stroke="{c["ln"]}"/>'
        )
    save("hero", 900, 312, body)

def divider():
    def body(c):
        return (
            f'<defs><linearGradient id="dl" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0"/>'
            f'<stop offset="30%" stop-color="{c["ac"]}" stop-opacity="0.55"/>'
            f'<stop offset="70%" stop-color="{c["ac2"]}" stop-opacity="0.55"/>'
            f'<stop offset="100%" stop-color="{c["ac2"]}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="ds" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["ac2"]}" stop-opacity="0"/>'
            f'<stop offset="50%" stop-color="{c["ac2"]}" stop-opacity="1"/>'
            f'<stop offset="100%" stop-color="{c["ac2"]}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="dc"><rect width="900" height="8"/></clipPath></defs>'
            f'<g clip-path="url(#dc)">'
            f'<rect x="0" y="3.5" width="900" height="1" fill="url(#dl)"/>'
            f'<rect class="sh" x="0" y="3" width="160" height="2" rx="1" fill="url(#ds)"/>'
            f'</g>'
        )
    save("divider", 900, 8, body)

def project_cards():
    for slug, num, name, l1, l2, tags, accent_key in PROJECTS:
        def make_body(c, num=num, name=name, l1=l1, l2=l2, tags=tags, accent_key=accent_key):
            ac = c[accent_key]
            # Calculate tag pills layout
            pills = ""
            px = 26
            for i, tg in enumerate(tags):
                w = max(54, int(len(tg) * 7.2 + 22))
                pills += (
                    f'<rect x="{px}" y="138" width="{w}" height="22" rx="11" fill="{c["tag_bg"]}" stroke="{c["ln"]}"/>'
                    + tx(px + w / 2, 152.5, tg, 10.5, c["tag_fg"], 500, "middle")
                )
                px += w + 8
            return (
                f'<defs><clipPath id="pc"><rect x=".5" y=".5" width="439" height="179" rx="16"/></clipPath></defs>'
                f'<g clip-path="url(#pc)">'
                f'<rect width="440" height="180" fill="{c["bg_card"]}"/>'
                f'<rect x="0" y="0" width="440" height="3" fill="{ac}" opacity="0.9"/>'
                f'<circle cx="405" cy="24" r="78" fill="{ac}" opacity="0.06"/>'
                + tx(26, 38, num, 11.5, ac, 700, "start", 'letter-spacing="1.4"')
                + tx(414, 38, "LIVE  ↗", 11, c["mu"], 600, "end", 'letter-spacing="0.8"')
                + tx(26, 74, name, 25, c["fg"], 700, "start", 'letter-spacing="-0.6"')
                + tx(26, 101, l1, 13.5, c["mu"], 400)
                + tx(26, 120, l2, 13.5, c["mu"], 400)
                + pills
                + f'</g>'
                f'<rect x=".5" y=".5" width="439" height="179" rx="16" fill="none" stroke="{c["ln"]}"/>'
            )
        save(f"project-{slug}", 440, 180, make_body)

def achievements_banner():
    def body(c):
        return (
            f'<defs>'
            f'<linearGradient id="ag1" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["warn"]}" stop-opacity="0.14"/>'
            f'<stop offset="100%" stop-color="{c["warn"]}" stop-opacity="0.02"/></linearGradient>'
            f'<linearGradient id="ag2" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0.14"/>'
            f'<stop offset="100%" stop-color="{c["ac"]}" stop-opacity="0.02"/></linearGradient>'
            f'</defs>'
            # Left Card: HackForge 2.0
            f'<g class="u">'
            f'<rect x=".5" y=".5" width="439" height="111" rx="16" fill="{c["bg_card"]}" stroke="{c["ln"]}"/>'
            f'<rect x="1" y="1" width="438" height="110" rx="15.5" fill="url(#ag1)"/>'
            f'<circle cx="48" cy="56" r="24" fill="{c["warn"]}" opacity="0.16"/>'
            + tx(48, 63, "01", 18, c["warn"], 700, "middle")
            + tx(88, 42, "1ST POSITION", 11, c["warn"], 700, "start", 'letter-spacing="1.4"')
            + tx(88, 67, "HackForge 2.0", 21, c["fg"], 700, "start", 'letter-spacing="-0.4"')
            + tx(88, 88, "24-hour hackathon", 13, c["mu"], 400)
            + f'</g>'
            # Right Card: NEXHACK 2.0
            f'<g class="u" style="animation-delay:.12s">'
            f'<rect x="460.5" y=".5" width="439" height="111" rx="16" fill="{c["bg_card"]}" stroke="{c["ln"]}"/>'
            f'<rect x="461" y="1" width="438" height="110" rx="15.5" fill="url(#ag2)"/>'
            f'<circle cx="508" cy="56" r="24" fill="{c["ac"]}" opacity="0.16"/>'
            + tx(508, 63, "02", 18, c["ac"], 700, "middle")
            + tx(548, 42, "1ST RUNNER-UP", 11, c["ac"], 700, "start", 'letter-spacing="1.4"')
            + tx(548, 67, "NEXHACK 2.0", 21, c["fg"], 700, "start", 'letter-spacing="-0.4"')
            + tx(548, 88, "24-hour national level hackathon", 13, c["mu"], 400)
            + f'</g>'
        )
    save("achievements", 900, 112, body)

def card(name, title, big, big_label, stats, weeks, footer, palette_key, accent_grad, today, breakdown=None):
    h = 338 if breakdown else 318
    def body(c):
        g1, g2 = c[accent_grad[0]], c[accent_grad[1]]
        pal = c[palette_key]
        b = (
            f'<defs>'
            f'<linearGradient id="top{name}" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{g1}"/><stop offset="100%" stop-color="{g2}"/></linearGradient>'
            f'<clipPath id="cc{name}"><rect x=".5" y=".5" width="899" height="{h - 1}" rx="18"/></clipPath>'
            f'</defs>'
            f'<g clip-path="url(#cc{name})">'
            f'<rect width="900" height="{h}" fill="{c["bg_card"]}"/>'
            f'<rect x="0" y="0" width="900" height="3" fill="url(#top{name})"/>'
            f'<circle cx="48" cy="40" r="4.5" fill="{g1}" class="p" style="transform-box:fill-box;transform-origin:center"/>'
            + tx(62, 45, title, 16.5, c["fg"], 700)
            + tx(866, 45, footer, 12.5, c["mu"], 500, "end")
            + f'<g class="u">'
            + tx(34, 112, big, 48, c["fg"], 700, extra='letter-spacing="-1.5"')
            + tx(36, 138, big_label, 13, c["mu"], 400)
            + f'</g>'
        )
        for i, (val, lab) in enumerate(stats):
            x = 345 + i * 182
            b += (
                f'<line x1="{x - 24}" y1="78" x2="{x - 24}" y2="140" stroke="{c["ln"]}"/>'
                f'<g class="u" style="animation-delay:{.08 * (i + 1):.2f}s">'
                + tx(x, 110, val, 29, c["fg"], 700)
                + tx(x, 137, lab, 12.5, c["mu"], 400)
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
                f'<rect class="gl" style="animation-delay:.24s" x="{34 + we + wm:.1f}" y="156" width="{wh:.1f}" height="7" rx="3.5" fill="{c["hard"]}"/>'
            )
            grid_top = 200
        else:
            b += f'<line x1="34" y1="164" x2="866" y2="164" stroke="{c["ln"]}"/>'

        # Month labels
        start = today - dt.timedelta((today.weekday() + 1) % 7 + 364)
        last_m = None
        for i in range(53):
            col_date = start + dt.timedelta(i * 7)
            if col_date.month != last_m and col_date.day <= 14:
                b += tx(34 + i * 15.75, grid_top - 6, col_date.strftime("%b"), 10, c["mu"], 500)
                last_m = col_date.month

        # Heatmap squares
        for i, col in enumerate(weeks[-53:]):
            b += f'<g class="f" style="animation-delay:{i * .014:.3f}s">' + "".join(
                f'<rect x="{34 + i * 15.75:.1f}" y="{grid_top + r * 15}" width="12" height="12" rx="3" fill="{pal[lv]}"/>'
                for r, lv in enumerate(col) if lv is not None
            ) + '</g>'

        # Legend
        ly = grid_top + 7 * 15 + 12
        b += tx(746, ly + 9, "Less", 10, c["mu"], 500, "end")
        for idx, col_hex in enumerate(pal):
            b += f'<rect x="{754 + idx * 16}" y="{ly}" width="11" height="11" rx="2.5" fill="{col_hex}"/>'
        b += tx(840, ly + 9, "More", 10, c["mu"], 500, "start")
        b += f'</g><rect x=".5" y=".5" width="899" height="{h - 1}" rx="18" fill="none" stroke="{c["ln"]}"/>'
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
        grid(levels, today), f"@{GH}", "gh", ("ok", "ac2"), today,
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
        LC, "lc", ("warn", "ac"), today,
        breakdown=(solved["Easy"], solved["Medium"], solved["Hard"]),
    )

if __name__ == "__main__":
    today = dt.datetime.now(dt.timezone.utc).date()
    hero()
    divider()
    project_cards()
    achievements_banner()
    failed = False
    for fn in (github, leetcode):  # a failed source keeps its previous card
        try:
            fn(today)
        except Exception as e:
            print(fn.__name__, "failed:", e, file=sys.stderr)
            failed = True
    sys.exit(1 if failed else 0)
