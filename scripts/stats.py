#!/usr/bin/env python3
"""Builds minimal Monochrome (Black / Grey / White + subtle Red accent) portfolio SVGs."""
import datetime as dt, html, json, re, sys, urllib.request

GH, LC = "pushpender1043", "pushpender_1043"

C = {
    "bg": "#09090b",      # matte obsidian (matches hero-mono.png)
    "card": "#111114",    # elevated charcoal
    "card2": "#18181b",   # subtle surface
    "ln": "#242429",      # clean hairline
    "fg": "#f4f4f5",      # crisp white
    "mu": "#a1a1aa",      # clear readable grey
    "dim": "#71717a",     # understated muted label
    "red": "#dc2626",     # minimal Leica-style red accent
    "gh": ["#1a1a1f", "#3f3f46", "#71717a", "#d4d4d8", "#f4f4f5"],
    "lc": ["#1a1a1f", "#3f3f46", "#71717a", "#a1a1aa", "#f4f4f5"],
}

CSS = (
    "text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif}"
    ".u{animation:u .75s cubic-bezier(.22,1,.36,1) both}"
    "@keyframes u{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}"
    ".f{animation:f .5s ease both}@keyframes f{from{opacity:0}to{opacity:1}}"
    ".g{transform-box:fill-box;transform-origin:left center;animation:g .9s cubic-bezier(.22,1,.36,1) both}"
    "@keyframes g{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
    ".p{animation:p 2.4s ease-in-out infinite}"
    "@keyframes p{0%,100%{opacity:1}50%{opacity:.35}}"
    "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
)

def esc(s):
    return html.escape(str(s), quote=True)

def tx(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'

def save(filename, w, h, body):
    with open(f"assets/{filename}", "w", encoding="utf-8") as f:
        f.write(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<style>{CSS}</style>{body}</svg>'
        )

def projects_header():
    body = (
        f'<rect width="900" height="68" fill="{C["bg"]}"/>'
        f'<line x1="20" y1="12" x2="880" y2="12" stroke="{C["ln"]}"/>'
        f'<circle cx="25" cy="44" r="3" fill="{C["red"]}"/>'
        + tx(38, 49, "Selected Projects", 20, C["fg"], 600, "start", 'letter-spacing="-0.3"')
        + tx(880, 48, "Click any card to open live", 12, C["dim"], 400, "end")
    )
    save("mono-projects-header.svg", 900, 68, body)

def project_card(slug, num, name, line1, line2, wide=False):
    w, h = (434, 152) if wide else (284, 168)
    body = (
        f'<rect width="{w}" height="{h}" fill="{C["bg"]}"/>'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{C["card"]}" stroke="{C["ln"]}"/>'
        # Minimal red index number + clean arrow
        + tx(24, 38, num, 12, C["red"], 700, "start", 'letter-spacing="1"')
        + tx(w - 24, 38, "↗", 15, C["dim"], 500, "end")
        # Clean bold white title (readable sans!)
        + tx(24, 76, name, 22, C["fg"], 600, "start", 'letter-spacing="-0.4"')
        # Generous readable 2-line description
        + tx(24, 108, line1, 13, C["mu"], 400)
        + tx(24, 128, line2, 13, C["mu"], 400)
    )
    save(f"mono-proj-{slug}.svg", w, h, body)

def editorial_panel():
    """Spacious, super-readable 2-column monochrome Experience, Education, Achievements & Quote."""
    body = (
        f'<rect width="900" height="392" fill="{C["bg"]}"/>'
        f'<line x1="20" y1="22" x2="880" y2="22" stroke="{C["ln"]}"/>'
        # LEFT: Experience & Education
        f'<circle cx="25" cy="56" r="3" fill="{C["red"]}"/>'
        + tx(38, 61, "Experience", 19, C["fg"], 600, "start", 'letter-spacing="-0.3"')
        # Row 1: Bharti Airtel
        + tx(24, 102, "Bharti Airtel", 16, C["fg"], 600)
        + tx(434, 102, "2026", 12.5, C["dim"], 500, "end")
        + tx(24, 122, "Software Developer Intern", 13, C["mu"], 500)
        + tx(24, 142, "Built DatX, a prototype 5G network analytics dashboard", 12.5, C["dim"], 400)
        + tx(24, 159, "with TypeScript, React and Supabase.", 12.5, C["dim"], 400)
        + f'<line x1="24" y1="176" x2="434" y2="176" stroke="{C["ln"]}"/>'
        # Row 2: JAC Nutrition
        + tx(24, 204, "JAC Nutrition", 16, C["fg"], 600)
        + tx(434, 204, "2026", 12.5, C["dim"], 500, "end")
        + tx(24, 224, "Full Stack Developer Intern", 13, C["mu"], 500)
        + tx(24, 244, "Worked on the Myura Wellness e-commerce site and", 12.5, C["dim"], 400)
        + tx(24, 261, "built its admin panel with the MERN stack.", 12.5, C["dim"], 400)
        + f'<line x1="24" y1="278" x2="434" y2="278" stroke="{C["ln"]}"/>'
        # Row 3: Skilligence EdTech
        + tx(24, 306, "Skilligence EdTech", 16, C["fg"], 600)
        + tx(434, 306, "2025", 12.5, C["dim"], 500, "end")
        + tx(24, 326, "Generative AI Intern", 13, C["mu"], 500)
        + tx(24, 346, "Built Sakhi, a desktop AI assistant, with Python", 12.5, C["dim"], 400)
        + tx(24, 363, "and Groq APIs.", 12.5, C["dim"], 400)

        # Subtle vertical divider
        + f'<line x1="464" y1="42" x2="464" y2="368" stroke="{C["ln"]}"/>'

        # RIGHT: Achievements + Education + Minimal Quote
        f'<circle cx="496" cy="56" r="3" fill="{C["red"]}"/>'
        + tx(509, 61, "Achievements", 19, C["fg"], 600, "start", 'letter-spacing="-0.3"')
        # Award 1
        + f'<rect x="492" y="84" width="388" height="62" rx="10" fill="{C["card"]}" stroke="{C["ln"]}"/>'
        + tx(514, 111, "01", 12, C["red"], 700, "start", 'letter-spacing="1"')
        + tx(546, 112, "1st Position · HackForge 2.0", 15, C["fg"], 600)
        + tx(546, 132, "24-hour hackathon", 12.5, C["dim"], 400)
        # Award 2
        + f'<rect x="492" y="158" width="388" height="62" rx="10" fill="{C["card"]}" stroke="{C["ln"]}"/>'
        + tx(514, 185, "02", 12, C["red"], 700, "start", 'letter-spacing="1"')
        + tx(546, 186, "1st Runner-Up · NEXHACK 2.0", 15, C["fg"], 600)
        + tx(546, 206, "24-hour national level hackathon", 12.5, C["dim"], 400)
        # Minimal Quote Card with signature thin red left bar
        + f'<rect x="492" y="242" width="388" height="126" rx="10" fill="{C["card"]}" stroke="{C["ln"]}"/>'
        + f'<rect x="492" y="266" width="3" height="78" rx="1.5" fill="{C["red"]}"/>'
        + tx(518, 282, "“I build web apps that are simple", 16.5, C["fg"], 500)
        + tx(518, 306, "to use, with AI where it helps.”", 16.5, C["fg"], 500)
        + tx(518, 342, "B.Tech CSE  ·  Geeta University  ·  2023–2027", 12, C["dim"], 400)
    )
    save("mono-editorial.svg", 900, 392, body)

def toolkit_panel():
    rows = [
        ("Languages", "TypeScript  ·  JavaScript  ·  Python  ·  C++  ·  SQL"),
        ("Frontend", "React  ·  Tailwind CSS  ·  Framer Motion  ·  Vite"),
        ("Backend", "Node.js  ·  Express  ·  Socket.IO  ·  WebRTC  ·  REST APIs"),
        ("Data & Cloud", "MongoDB  ·  Supabase  ·  Firebase  ·  Vercel  ·  GCP"),
        ("AI", "Groq API  ·  Gemini API  ·  Prompt Engineering  ·  Hugging Face"),
    ]
    rows_svg = ""
    for i, (label, items) in enumerate(rows):
        y = 104 + i * 34
        rows_svg += (
            tx(24, y, label, 13.5, C["fg"], 600)
            + tx(184, y, items, 13.5, C["mu"], 400)
        )
        if i < len(rows) - 1:
            rows_svg += f'<line x1="24" y1="{y + 13}" x2="876" y2="{y + 13}" stroke="{C["ln"]}" opacity="0.65"/>'

    body = (
        f'<rect width="900" height="266" fill="{C["bg"]}"/>'
        f'<line x1="20" y1="16" x2="880" y2="16" stroke="{C["ln"]}"/>'
        f'<circle cx="25" cy="50" r="3" fill="{C["red"]}"/>'
        + tx(38, 55, "Toolkit", 19, C["fg"], 600, "start", 'letter-spacing="-0.3"')
        + rows_svg
    )
    save("mono-toolkit.svg", 900, 266, body)

def connect_icons():
    """4 crisp, minimal monochrome clickable SVG icon tiles."""
    icons = {
        "linkedin": (
            '<path d="M16 14.5v-1.2h-2.6V22H16v-4.6c0-1.2.5-2 1.6-2 1 0 1.4.7 1.4 2V22h2.6v-5.2c0-2.2-1.2-3.3-3-3.3-1.2 0-2 .6-2.6 1.5z" fill="#f4f4f5"/>'
            '<rect x="9.8" y="13.3" width="2.6" height="8.7" fill="#f4f4f5"/>'
            '<circle cx="11.1" cy="10.2" r="1.5" fill="#f4f4f5"/>'
        ),
        "leetcode": (
            '<path d="M18.6 19.3l-2.3 2.3a3.6 3.6 0 0 1-5.1 0L8.8 19.2a3.6 3.6 0 0 1 0-5.1l2.4-2.4a3.6 3.6 0 0 1 5.1 0l2.2 2.2" fill="none" stroke="#f4f4f5" stroke-width="2" stroke-linecap="round"/>'
            '<path d="M14.2 16.5h6.5" stroke="#dc2626" stroke-width="2.1" stroke-linecap="round"/>'
        ),
        "hf": (
            '<circle cx="16" cy="16" r="7.5" fill="none" stroke="#f4f4f5" stroke-width="1.8"/>'
            '<circle cx="13.5" cy="14.5" r="1.1" fill="#f4f4f5"/>'
            '<circle cx="18.5" cy="14.5" r="1.1" fill="#f4f4f5"/>'
            '<path d="M12.6 18.2c.9 1.6 2.1 2.2 3.4 2.2s2.5-.6 3.4-2.2" fill="none" stroke="#f4f4f5" stroke-width="1.7" stroke-linecap="round"/>'
        ),
        "email": (
            '<rect x="8" y="10.5" width="16" height="11" rx="2.2" fill="none" stroke="#f4f4f5" stroke-width="1.8"/>'
            '<path d="M8.8 11.4l7.2 5.4 7.2-5.4" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    }
    for name, path in icons.items():
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 32 32">'
            f'<rect x=".5" y=".5" width="31" height="31" rx="8" fill="{C["card"]}" stroke="{C["ln"]}"/>'
            f'{path}</svg>'
        )
        with open(f"assets/mono-icon-{name}.svg", "w", encoding="utf-8") as f:
            f.write(svg)

def footer_text():
    body = (
        f'<rect width="900" height="72" fill="{C["bg"]}"/>'
        f'<line x1="20" y1="12" x2="880" y2="12" stroke="{C["ln"]}"/>'
        + tx(450, 48, "Let’s build something useful.", 16, C["fg"], 500, "middle")
    )
    save("mono-footer.svg", 900, 72, body)

def card(filename, title, big, big_label, stats, weeks, footer, palette_key, today, breakdown=None):
    pal = C[palette_key]
    h = 316 if breakdown else 302
    b = (
        f'<rect width="900" height="{h}" fill="{C["bg"]}"/>'
        f'<rect x="20.5" y=".5" width="859" height="{h - 1}" rx="12" fill="{C["card"]}" stroke="{C["ln"]}"/>'
        f'<circle cx="48" cy="36" r="3.5" fill="{C["red"]}" class="p"/>'
        + tx(62, 41, title, 16, C["fg"], 600)
        + tx(856, 41, footer, 12.5, C["dim"], 500, "end")
        + f'<g class="u">'
        + tx(44, 102, big, 44, C["fg"], 600, extra='letter-spacing="-1.2"')
        + tx(46, 126, big_label, 12.5, C["mu"], 400)
        + f'</g>'
    )
    for i, (val, lab) in enumerate(stats):
        x = 348 + i * 176
        b += (
            f'<line x1="{x - 22}" y1="70" x2="{x - 22}" y2="126" stroke="{C["ln"]}"/>'
            f'<g class="u" style="animation-delay:{.08 * (i + 1):.2f}s">'
            + tx(x, 100, val, 26, C["fg"], 600)
            + tx(x, 125, lab, 12, C["dim"], 400)
            + f'</g>'
        )

    grid_top = 172
    if breakdown:
        easy, med, hard = breakdown
        tot = max(1, easy + med + hard)
        bw = 812
        we = bw * easy / tot
        wm = bw * med / tot
        wh = bw - we - wm
        b += (
            f'<rect x="44" y="144" width="{bw}" height="5" rx="2.5" fill="{C["card2"]}"/>'
            f'<rect class="g" x="44" y="144" width="{we:.1f}" height="5" rx="2.5" fill="#d4d4d8"/>'
            f'<rect class="g" style="animation-delay:.1s" x="{44 + we:.1f}" y="144" width="{wm:.1f}" height="5" fill="#71717a"/>'
            f'<rect class="g" style="animation-delay:.2s" x="{44 + we + wm:.1f}" y="144" width="{wh:.1f}" height="5" rx="2.5" fill="{C["red"]}"/>'
        )
        grid_top = 184
    else:
        b += f'<line x1="44" y1="150" x2="856" y2="150" stroke="{C["ln"]}"/>'

    start = today - dt.timedelta((today.weekday() + 1) % 7 + 364)
    last_m = None
    for i in range(53):
        col_date = start + dt.timedelta(i * 7)
        if col_date.month != last_m and col_date.day <= 14:
            b += tx(44 + i * 15.35, grid_top - 6, col_date.strftime("%b"), 10, C["dim"], 500)
            last_m = col_date.month

    for i, col in enumerate(weeks[-53:]):
        b += f'<g class="f" style="animation-delay:{i * .014:.3f}s">' + "".join(
            f'<rect x="{44 + i * 15.35:.1f}" y="{grid_top + r * 14}" width="11" height="11" rx="2.5" fill="{pal[lv]}"/>'
            for r, lv in enumerate(col) if lv is not None
        ) + '</g>'

    ly = grid_top + 7 * 14 + 12
    b += tx(740, ly + 9, "Less", 9.5, C["dim"], 500, "end")
    for idx, col_hex in enumerate(pal):
        b += f'<rect x="{748 + idx * 15}" y="{ly}" width="10" height="10" rx="2" fill="{col_hex}"/>'
    b += tx(828, ly + 9, "More", 9.5, C["dim"], 500, "start")
    save(filename, 900, h, b)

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
    for out_name in ("mono-github.svg", "github-dark.svg", "github-light.svg"):
        card(
            out_name, "GitHub", total.group(1), "contributions in the last year",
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
    for out_name in ("mono-leetcode.svg", "leetcode-dark.svg", "leetcode-light.svg"):
        card(
            out_name, "LeetCode", solved["All"],
            f'solved · {solved["Easy"]} easy · {solved["Medium"]} medium · {solved["Hard"]} hard',
            [(cur, "current streak"), (best, "longest streak"), (len(days), "active days · 2 years")],
            grid({d: 1 if n == 1 else 2 if n <= 3 else 3 if n <= 6 else 4 for d, n in days.items()}, today),
            LC, "lc", today,
            breakdown=(solved["Easy"], solved["Medium"], solved["Hard"]),
        )

if __name__ == "__main__":
    today = dt.datetime.now(dt.timezone.utc).date()
    projects_header()
    project_card("evalynx", "01", "Evalynx", "Smart exam platform with AI questions", "and on-device proctoring.")
    project_card("lexi", "02", "Lexi", "AI companion with multilingual chat,", "voice calls and habit tracking.")
    project_card("agrotech", "03", "AgroTech", "Smart farming with crop disease", "detection and mandi prices.")
    project_card("growtix", "04", "Growtix", "AI coding practice with a code editor, hints", "and ranking.", wide=True)
    project_card("chitchat", "05", "ChitChat", "Real-time chat with audio and video calls.", "Built with Socket.IO & WebRTC.", wide=True)
    editorial_panel()
    toolkit_panel()
    connect_icons()
    footer_text()
    failed = False
    for fn in (github, leetcode):
        try:
            fn(today)
        except Exception as e:
            print(fn.__name__, "failed:", e, file=sys.stderr)
            failed = True
    sys.exit(1 if failed else 0)
