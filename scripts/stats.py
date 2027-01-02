#!/usr/bin/env python3
"""Builds the unified Electric Blue & Obsidian editorial portfolio SVGs. Run by GitHub Actions."""
import datetime as dt, html, json, re, sys, urllib.request

GH, LC = "pushpender1043", "pushpender_1043"

# Shared seamless palette across ALL bands (matches assets/hero-blue.png!)
BLUE = {
    "bg": "#06090f",
    "card": "#0b1120",
    "card2": "#0e172a",
    "ln": "#1c2841",
    "ln_hi": "#2563eb",
    "fg": "#f8fafc",
    "mu": "#94a3b8",
    "dim": "#64748b",
    "ac": "#38bdf8",     # Ice Sky
    "ac2": "#3b82f6",    # Electric Blue
    "ac3": "#2563eb",    # Royal Cobalt
    "deep": "#0f2347",
    "ok": "#38bdf8",
    "warn": "#60a5fa",
    "hard": "#2563eb",
    "gh": ["#111a2e", "#1e3a8a", "#1d4ed8", "#3b82f6", "#38bdf8"],
    "lc": ["#111a2e", "#164e63", "#0284c7", "#38bdf8", "#7dd3fc"],
}

CSS = (
    "text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif}"
    ".cond{font-family:Impact,'Arial Narrow','Franklin Gothic Condensed','Segoe UI',sans-serif}"
    ".script{font-family:'Brush Script MT','Segoe Script',Georgia,serif;font-style:italic}"
    ".u{animation:u .8s cubic-bezier(.22,1,.36,1) both}"
    "@keyframes u{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}"
    ".f{animation:f .5s ease both}@keyframes f{from{opacity:0}to{opacity:1}}"
    ".g{transform-box:fill-box;transform-origin:left center;animation:g 1s cubic-bezier(.22,1,.36,1) both}"
    "@keyframes g{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
    ".p{animation:p 2.4s ease-in-out infinite}"
    "@keyframes p{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.4;transform:scale(.85)}}"
    ".sh{animation:sh 5.5s linear infinite}"
    "@keyframes sh{0%{transform:translateX(-220px)}100%{transform:translateX(1120px)}}"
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
    c = BLUE
    body = (
        f'<defs>'
        f'<linearGradient id="hdg" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="{c["ac"]}"/><stop offset="100%" stop-color="{c["ac3"]}" stop-opacity="0"/></linearGradient>'
        f'</defs>'
        f'<rect width="900" height="62" fill="{c["bg"]}"/>'
        f'<line x1="20" y1="10" x2="880" y2="10" stroke="{c["ln"]}"/>'
        f'<rect x="20" y="9" width="120" height="2" fill="url(#hdg)"/>'
        + tx(20, 44, "SELECTED PROJECTS", 22, c["fg"], 700, "start", 'class="cond" letter-spacing="1.4"')
        + tx(852, 41, "CLICK ANY CARD TO OPEN LIVE DEMO", 10.5, c["mu"], 600, "end", 'letter-spacing="1.2"')
        + tx(878, 42, "→", 15, c["ac"], 700, "end")
    )
    save("blue-projects-header.svg", 900, 62, body)

def project_card(slug, num, name, subtitle, preview_kicker, preview_big, tags, wide=False):
    c = BLUE
    w, h = (434, 212) if wide else (284, 212)
    pw = w - 20
    # Mini stylized UI mockup inside preview area (gives real portfolio screenshot feel!)
    if slug == "evalynx":
        ui = (
            f'<rect x="20" y="64" width="110" height="8" rx="4" fill="{c["ac"]}" opacity="0.7"/>'
            f'<rect x="20" y="79" width="170" height="5" rx="2.5" fill="{c["mu"]}" opacity="0.35"/>'
            f'<rect x="20" y="90" width="136" height="5" rx="2.5" fill="{c["mu"]}" opacity="0.25"/>'
            f'<rect x="206" y="60" width="46" height="36" rx="6" fill="{c["ac3"]}" opacity="0.35" stroke="{c["ac"]}" stroke-opacity="0.5"/>'
            f'<circle cx="229" cy="78" r="9" fill="none" stroke="{c["ac"]}" stroke-width="2"/>'
        )
    elif slug == "lexi":
        ui = (
            f'<rect x="20" y="64" width="120" height="16" rx="8" fill="{c["ac3"]}" opacity="0.45"/>'
            f'<rect x="112" y="86" width="140" height="16" rx="8" fill="{c["ac"]}" opacity="0.25" stroke="{c["ac"]}" stroke-opacity="0.4"/>'
            f'<circle cx="238" cy="50" r="3" fill="{c["ac"]}" class="p" style="transform-box:fill-box;transform-origin:center"/>'
        )
    elif slug == "agrotech":
        ui = (
            f'<polyline points="20,96 64,78 108,86 156,64 206,72 250,54" fill="none" stroke="{c["ac"]}" stroke-width="2.2" opacity="0.85"/>'
            f'<circle cx="156" cy="64" r="3.5" fill="{c["fg"]}"/>'
            f'<circle cx="250" cy="54" r="4" fill="{c["ac"]}"/>'
            f'<rect x="20" y="102" width="230" height="1" fill="{c["ln"]}"/>'
        )
    elif slug == "growtix":
        ui = (
            f'<rect x="24" y="58" width="175" height="6" rx="3" fill="{c["ac"]}" opacity="0.65"/>'
            f'<rect x="40" y="71" width="220" height="5" rx="2.5" fill="{c["mu"]}" opacity="0.4"/>'
            f'<rect x="40" y="83" width="160" height="5" rx="2.5" fill="{c["ac2"]}" opacity="0.5"/>'
            f'<rect x="24" y="95" width="110" height="5" rx="2.5" fill="{c["mu"]}" opacity="0.3"/>'
            f'<rect x="330" y="58" width="76" height="44" rx="7" fill="{c["deep"]}" stroke="{c["ac"]}" stroke-opacity="0.4"/>'
            + tx(368, 86, "#1", 18, c["ac"], 700, "middle", 'class="cond"')
        )
    else:  # chitchat
        ui = (
            f'<rect x="24" y="60" width="150" height="18" rx="9" fill="{c["ac3"]}" opacity="0.45"/>'
            f'<rect x="230" y="84" width="176" height="18" rx="9" fill="{c["ac"]}" opacity="0.22" stroke="{c["ac"]}" stroke-opacity="0.45"/>'
            f'<circle cx="384" cy="52" r="14" fill="{c["deep"]}" stroke="{c["ac"]}" stroke-opacity="0.5"/>'
            + tx(384, 56, "●", 9, c["ac"], 700, "middle")
        )

    pills = ""
    px = 68 if wide else 56
    for tg in tags:
        tw = max(48, int(len(tg) * 6.4 + 14))
        pills += (
            f'<rect x="{px}" y="176" width="{tw}" height="18" rx="3" fill="{c["card2"]}" stroke="{c["ln"]}"/>'
            + tx(px + tw / 2, 188, tg.upper(), 8.5, c["mu"], 600, "middle", 'letter-spacing="0.5"')
        )
        px += tw + 6

    body = (
        f'<defs>'
        f'<linearGradient id="pg{num}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="#0f2554"/>'
        f'<stop offset="55%" stop-color="#0a162e"/>'
        f'<stop offset="100%" stop-color="#060c1a"/></linearGradient>'
        f'<radialGradient id="pr{num}" cx="85%" cy="15%" r="60%">'
        f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0.28"/>'
        f'<stop offset="100%" stop-color="{c["ac"]}" stop-opacity="0"/></radialGradient>'
        f'<clipPath id="pc{num}"><rect x="10" y="10" width="{pw}" height="108" rx="8"/></clipPath>'
        f'</defs>'
        f'<rect width="{w}" height="{h}" fill="{c["bg"]}"/>'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{c["card"]}" stroke="{c["ln"]}"/>'
        f'<g clip-path="url(#pc{num})">'
        f'<rect x="10" y="10" width="{pw}" height="108" fill="url(#pg{num})"/>'
        f'<rect x="10" y="10" width="{pw}" height="108" fill="url(#pr{num})"/>'
        + tx(22, 30, preview_kicker.upper(), 8.5, c["ac"], 700, "start", 'letter-spacing="1.4"')
        + tx(22, 48, preview_big.upper(), 16, c["fg"], 700, "start", 'class="cond" letter-spacing="0.8"')
        + ui
        + f'</g>'
        f'<rect x="10" y="10" width="{pw}" height="108" rx="8" fill="none" stroke="{c["ln"]}"/>'
        # Number + title + arrow (matches reference image directly!)
        + tx(18, 165, num, 34, c["ac"], 700, "start", 'class="cond"')
        + tx(68 if wide else 56, 148, name.upper(), 17, c["fg"], 700, "start", 'letter-spacing="0.6"')
        + tx(68 if wide else 56, 165, subtitle, 10.5, c["mu"], 400)
        + pills
        + tx(w - 18, 164, "→", 18, c["ac"], 700, "end")
    )
    save(f"blue-proj-{slug}.svg", w, h, body)

def editorial_panel():
    """Exact 3-column editorial section matching reference screenshot — unified inside #06090f."""
    c = BLUE
    skills = [
        "TypeScript", "JavaScript", "Python", "C++", "SQL",
        "React", "Tailwind", "Node.js", "Express", "Socket.IO",
        "WebRTC", "MongoDB", "Supabase", "Firebase", "Groq API",
        "Gemini API", "Hugging Face", "Framer Motion",
    ]
    skill_svg = ""
    sx, sy = 28, 250
    for sk in skills:
        sw = max(54, int(len(sk) * 5.9 + 18))
        if sx + sw > 296:
            sx = 28
            sy += 24
        skill_svg += (
            f'<rect x="{sx}" y="{sy}" width="{sw}" height="19" rx="3" fill="{c["card2"]}" stroke="{c["ln"]}"/>'
            + tx(sx + sw / 2, sy + 13, sk, 9, c["fg"], 500, "middle")
        )
        sx += sw + 6

    steps = [
        ("01", "DISCOVER", "Problem framing & clean UX goals"),
        ("02", "ARCHITECT", "Scalable APIs, schema & system flow"),
        ("03", "BUILD + AI", "Fast UI with AI where it truly helps"),
        ("04", "SHIP", "Testing, deployment & polish"),
    ]
    proc_svg = f'<line x1="378" y1="88" x2="378" y2="232" stroke="{c["ln"]}" stroke-width="1.5"/>'
    for i, (num, title, desc) in enumerate(steps):
        py = 88 + i * 48
        proc_svg += (
            tx(338, py + 5, num, 14, c["ac"], 700, "start", 'class="cond"')
            + f'<circle cx="378" cy="{py}" r="12" fill="{c["card2"]}" stroke="{c["ac"]}" stroke-width="1.2"/>'
            + f'<circle cx="378" cy="{py}" r="3.5" fill="{c["ac"]}"/>'
            + tx(400, py - 2, title, 11.5, c["fg"], 700, "start", 'letter-spacing="0.6"')
            + tx(400, py + 13, desc, 9.8, c["mu"], 400)
        )

    body = (
        f'<defs>'
        f'<linearGradient id="qb" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="#0ea5e9"/>'
        f'<stop offset="48%" stop-color="#1d4ed8"/>'
        f'<stop offset="100%" stop-color="#0c1d45"/></linearGradient>'
        f'</defs>'
        f'<rect width="900" height="390" fill="{c["bg"]}"/>'
        f'<line x1="20" y1="14" x2="880" y2="14" stroke="{c["ln"]}"/>'
        # Column 1: Education, Experience & Skills
        + tx(28, 46, "EDUCATION & EXPERIENCE", 16, c["fg"], 700, "start", 'class="cond" letter-spacing="1.2"')
        + tx(28, 68, "EDUCATION", 9.5, c["ac"], 700, "start", 'letter-spacing="1.3"')
        + tx(28, 86, "B.Tech CSE · Geeta University", 12, c["fg"], 700)
        + tx(296, 86, "2023–2027", 9.5, c["ac"], 700, "end")
        + f'<line x1="28" y1="100" x2="296" y2="100" stroke="{c["ln"]}"/>'
        + tx(28, 120, "EXPERIENCE", 9.5, c["ac"], 700, "start", 'letter-spacing="1.3"')
        + tx(28, 140, "Bharti Airtel · SDE Intern", 11.5, c["fg"], 700)
        + tx(296, 140, "2026", 9.5, c["ac"], 700, "end")
        + tx(28, 154, "DatX 5G analytics dashboard", 9.5, c["mu"], 400)
        + tx(28, 174, "JAC Nutrition · Full Stack Intern", 11.5, c["fg"], 700)
        + tx(296, 174, "2026", 9.5, c["ac"], 700, "end")
        + tx(28, 188, "Myura Wellness e-comm & admin", 9.5, c["mu"], 400)
        + tx(28, 208, "Skilligence EdTech · Gen AI Intern", 11.5, c["fg"], 700)
        + tx(296, 208, "2025", 9.5, c["ac"], 700, "end")
        + tx(28, 222, "Sakhi desktop AI assistant", 9.5, c["mu"], 400)
        + f'<line x1="28" y1="234" x2="296" y2="234" stroke="{c["ln"]}"/>'
        + tx(28, 245, "SKILLS", 9, c["ac"], 700, "start", 'letter-spacing="1.3"')
        + skill_svg
        # Vertical divider
        + f'<line x1="316" y1="28" x2="316" y2="370" stroke="{c["ln"]}"/>'
        # Column 2: Work Process & Achievements
        + tx(338, 46, "WORK PROCESS", 16, c["fg"], 700, "start", 'class="cond" letter-spacing="1.2"')
        + proc_svg
        + f'<line x1="338" y1="274" x2="606" y2="274" stroke="{c["ln"]}"/>'
        + tx(338, 296, "ACHIEVEMENTS", 9.5, c["ac"], 700, "start", 'letter-spacing="1.3"')
        + f'<rect x="338" y="308" width="268" height="28" rx="6" fill="{c["card"]}" stroke="{c["ln"]}"/>'
        + tx(350, 326, "01", 13, c["ac"], 700, "start", 'class="cond"')
        + tx(374, 326, "1st · HackForge 2.0", 11, c["fg"], 700)
        + tx(594, 326, "24H", 9.5, c["mu"], 600, "end")
        + f'<rect x="338" y="342" width="268" height="28" rx="6" fill="{c["card"]}" stroke="{c["ln"]}"/>'
        + tx(350, 360, "02", 13, c["ac"], 700, "start", 'class="cond"')
        + tx(374, 360, "Runner-Up · NEXHACK 2.0", 11, c["fg"], 700)
        + tx(594, 360, "NAT", 9.5, c["mu"], 600, "end")
        # Column 3: Signature Blue Quote Card
        + f'<rect x="626" y="28" width="254" height="342" rx="14" fill="url(#qb)"/>'
        + tx(652, 86, "“", 72, "rgba(255,255,255,0.42)", 700)
        + tx(652, 132, "I build web apps", 21, "#ffffff", 700)
        + tx(652, 160, "that are simple to", 21, "#ffffff", 700)
        + tx(652, 188, "use, with AI where", 21, "#e0f2fe", 700)
        + tx(652, 216, "it truly helps.", 21, "#e0f2fe", 700)
        + tx(652, 280, "Pushpender", 30, "#ffffff", 400, "start", 'class="script"')
        + f'<line x1="652" y1="306" x2="716" y2="306" stroke="rgba(255,255,255,0.45)" stroke-width="1.4"/>'
        + tx(652, 330, "LET'S BUILD SOMETHING", 9.5, "rgba(255,255,255,0.85)", 700, "start", 'letter-spacing="1.2"')
        + tx(652, 344, "USEFUL TOGETHER.", 9.5, "rgba(255,255,255,0.85)", 700, "start", 'letter-spacing="1.2"')
    )
    save("blue-editorial.svg", 900, 390, body)

def footer_banner():
    c = BLUE
    body = (
        f'<defs>'
        f'<linearGradient id="fg" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0.25"/>'
        f'<stop offset="100%" stop-color="{c["ac3"]}" stop-opacity="0"/></linearGradient>'
        f'<radialGradient id="fl" cx="84%" cy="55%" r="35%">'
        f'<stop offset="0%" stop-color="{c["ac"]}" stop-opacity="0.26"/>'
        f'<stop offset="100%" stop-color="{c["bg"]}" stop-opacity="0"/></radialGradient>'
        f'</defs>'
        f'<rect width="900" height="176" fill="{c["bg"]}"/>'
        f'<rect width="900" height="176" fill="url(#fl)"/>'
        f'<line x1="20" y1="10" x2="880" y2="10" stroke="{c["ln"]}"/>'
        + tx(28, 62, "LET'S WORK", 34, c["fg"], 700, "start", 'class="cond" letter-spacing="1"')
        + tx(28, 96, "TOGETHER", 34, c["ac"], 700, "start", 'class="cond" letter-spacing="1"')
        + tx(28, 124, "Open to internships, freelance & full-time roles.", 11.5, c["mu"], 400)
        + f'<rect x="28" y="138" width="150" height="22" rx="11" fill="{c["deep"]}" stroke="{c["ac"]}" stroke-opacity="0.5"/>'
        + f'<circle cx="42" cy="149" r="3" fill="{c["ac"]}" class="p" style="transform-box:fill-box;transform-origin:center"/>'
        + tx(54, 152.5, "AVAILABLE FOR 2027", 9, c["ac"], 700, "start", 'letter-spacing="0.9"')
        # Contact rows
        + tx(368, 56, "EMAIL", 8.5, c["ac"], 700, "start", 'letter-spacing="1.2"')
        + tx(368, 72, "pushpendermishra01@gmail.com", 11.5, c["fg"], 500)
        + tx(368, 98, "GITHUB", 8.5, c["ac"], 700, "start", 'letter-spacing="1.2"')
        + tx(368, 114, "github.com/pushpender1043", 11.5, c["fg"], 500)
        + tx(368, 140, "LINKEDIN", 8.5, c["ac"], 700, "start", 'letter-spacing="1.2"')
        + tx(368, 156, "in/pushpender-mishra-230134296", 11.5, c["fg"], 500)
        # Minimal glowing blue code-laptop illustration on right (echoing reference!)
        + f'<rect x="652" y="36" width="212" height="114" rx="10" fill="{c["card"]}" stroke="{c["ln"]}"/>'
        + f'<rect x="652" y="36" width="212" height="22" rx="10" fill="{c["card2"]}"/>'
        + f'<circle cx="668" cy="47" r="3" fill="{c["ac"]}"/><circle cx="680" cy="47" r="3" fill="{c["ac2"]}"/><circle cx="692" cy="47" r="3" fill="{c["ln"]}"/>'
        + tx(668, 82, "WE BUILD", 14, c["fg"], 700, "start", 'class="cond" letter-spacing="1"')
        + tx(668, 102, "DIGITAL", 14, c["ac"], 700, "start", 'class="cond" letter-spacing="1"')
        + tx(668, 122, "EXPERIENCES", 14, c["fg"], 700, "start", 'class="cond" letter-spacing="1"')
        + f'<rect x="780" y="76" width="66" height="5" rx="2.5" fill="{c["ac"]}" opacity="0.7"/>'
        + f'<rect x="780" y="88" width="48" height="5" rx="2.5" fill="{c["mu"]}" opacity="0.4"/>'
        + f'<rect x="780" y="100" width="58" height="5" rx="2.5" fill="{c["ac2"]}" opacity="0.5"/>'
        + f'<rect x="636" y="150" width="244" height="7" rx="3.5" fill="{c["card2"]}" stroke="{c["ln"]}"/>'
    )
    save("blue-footer.svg", 900, 176, body)

def card(filename, title, big, big_label, stats, weeks, footer, palette_key, today, breakdown=None):
    c = BLUE
    pal = c[palette_key]
    h = 330 if breakdown else 312
    b = (
        f'<defs>'
        f'<linearGradient id="top{palette_key}" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="{c["ac"]}"/><stop offset="100%" stop-color="{c["ac3"]}"/></linearGradient>'
        f'<clipPath id="cc{palette_key}"><rect x="20" y=".5" width="860" height="{h - 1}" rx="12"/></clipPath>'
        f'</defs>'
        f'<rect width="900" height="{h}" fill="{c["bg"]}"/>'
        f'<g clip-path="url(#cc{palette_key})">'
        f'<rect x="20" y="0" width="860" height="{h}" fill="{c["card"]}"/>'
        f'<rect x="20" y="0" width="860" height="2.5" fill="url(#top{palette_key})"/>'
        f'<circle cx="48" cy="36" r="4" fill="{c["ac"]}" class="p" style="transform-box:fill-box;transform-origin:center"/>'
        + tx(62, 41, title.upper(), 14, c["fg"], 700, "start", 'class="cond" letter-spacing="1.2"')
        + tx(856, 41, footer, 11.5, c["ac"], 600, "end")
        + f'<g class="u">'
        + tx(44, 108, big, 48, c["ac"], 700, extra='class="cond" letter-spacing="0.5"')
        + tx(46, 132, big_label, 12, c["mu"], 400)
        + f'</g>'
    )
    for i, (val, lab) in enumerate(stats):
        x = 348 + i * 176
        b += (
            f'<line x1="{x - 22}" y1="74" x2="{x - 22}" y2="132" stroke="{c["ln"]}"/>'
            f'<g class="u" style="animation-delay:{.08 * (i + 1):.2f}s">'
            + tx(x, 106, val, 28, c["fg"], 700)
            + tx(x, 131, lab, 11.5, c["mu"], 400)
            + f'</g>'
        )

    grid_top = 180
    if breakdown:
        easy, med, hard = breakdown
        tot = max(1, easy + med + hard)
        bw = 812
        we = bw * easy / tot
        wm = bw * med / tot
        wh = bw - we - wm
        b += (
            f'<rect x="44" y="150" width="{bw}" height="6" rx="3" fill="{c["card2"]}"/>'
            f'<rect class="g" x="44" y="150" width="{we:.1f}" height="6" rx="3" fill="#7dd3fc"/>'
            f'<rect class="g" style="animation-delay:.12s" x="{44 + we:.1f}" y="150" width="{wm:.1f}" height="6" fill="#3b82f6"/>'
            f'<rect class="g" style="animation-delay:.24s" x="{44 + we + wm:.1f}" y="150" width="{wh:.1f}" height="6" rx="3" fill="#1e40af"/>'
        )
        grid_top = 194
    else:
        b += f'<line x1="44" y1="158" x2="856" y2="158" stroke="{c["ln"]}"/>'

    start = today - dt.timedelta((today.weekday() + 1) % 7 + 364)
    last_m = None
    for i in range(53):
        col_date = start + dt.timedelta(i * 7)
        if col_date.month != last_m and col_date.day <= 14:
            b += tx(44 + i * 15.35, grid_top - 6, col_date.strftime("%b"), 9.5, c["mu"], 500)
            last_m = col_date.month

    for i, col in enumerate(weeks[-53:]):
        b += f'<g class="f" style="animation-delay:{i * .014:.3f}s">' + "".join(
            f'<rect x="{44 + i * 15.35:.1f}" y="{grid_top + r * 14.5}" width="11.5" height="11.5" rx="2.5" fill="{pal[lv]}"/>'
            for r, lv in enumerate(col) if lv is not None
        ) + '</g>'

    ly = grid_top + 7 * 14.5 + 12
    b += tx(740, ly + 9, "Less", 9.5, c["mu"], 500, "end")
    for idx, col_hex in enumerate(pal):
        b += f'<rect x="{748 + idx * 15}" y="{ly}" width="10.5" height="10.5" rx="2" fill="{col_hex}"/>'
    b += tx(828, ly + 9, "More", 9.5, c["mu"], 500, "start")
    b += f'</g><rect x="20.5" y=".5" width="859" height="{h - 1}" rx="12" fill="none" stroke="{c["ln"]}"/>'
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
    for out_name in ("github-dark.svg", "github-light.svg", "blue-github.svg"):
        card(
            out_name, "GitHub Activity", total.group(1), "contributions in the last year",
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
    for out_name in ("leetcode-dark.svg", "leetcode-light.svg", "blue-leetcode.svg"):
        card(
            out_name, "LeetCode Activity", solved["All"],
            f'solved · {solved["Easy"]} easy · {solved["Medium"]} medium · {solved["Hard"]} hard',
            [(cur, "current streak"), (best, "longest streak"), (len(days), "active days · 2 years")],
            grid({d: 1 if n == 1 else 2 if n <= 3 else 3 if n <= 6 else 4 for d, n in days.items()}, today),
            LC, "lc", today,
            breakdown=(solved["Easy"], solved["Medium"], solved["Hard"]),
        )

if __name__ == "__main__":
    today = dt.datetime.now(dt.timezone.utc).date()
    projects_header()
    project_card("evalynx", "01", "Evalynx", "AI exam & proctoring", "AI EXAM PLATFORM", "EVALYNX", ["AI", "Proctoring"], wide=False)
    project_card("lexi", "02", "Lexi", "Multilingual AI companion", "VOICE & HABITS", "LEXI AI", ["AI", "Voice"], wide=False)
    project_card("agrotech", "03", "AgroTech", "Crop AI & mandi prices", "SMART FARMING", "AGROTECH", ["Vision AI"], wide=False)
    project_card("growtix", "04", "Growtix", "AI coding practice, hints & ranking", "DEV PRACTICE PLATFORM", "GROWTIX", ["Code Editor", "AI Hints", "Ranking"], wide=True)
    project_card("chitchat", "05", "ChitChat", "Real-time chat, audio & video calls", "WEBRTC MESSAGING", "CHITCHAT", ["WebRTC", "Socket.IO", "Live Calls"], wide=True)
    editorial_panel()
    footer_banner()
    failed = False
    for fn in (github, leetcode):
        try:
            fn(today)
        except Exception as e:
            print(fn.__name__, "failed:", e, file=sys.stderr)
            failed = True
    sys.exit(1 if failed else 0)
