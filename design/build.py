"""Builds every image used by README.md into ../assets.

Change the words or numbers here, then run:

    cd design
    npm i --no-save simple-icons@13 @fontsource-variable/schibsted-grotesk @fontsource/spline-sans-mono
    pip install playwright pillow && playwright install chromium   # plus poppler (pdftocairo)
    python build.py --shots ../../AP-Portfolio/public/projects

Type-only plates become SVG with outlined text, so no font has to load on GitHub.
Plates with a screenshot become WebP at 2x.
"""
import argparse, io, json, pathlib, re, subprocess, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("--shots", required=True)
ap.add_argument("--modules", default="node_modules")
ap.add_argument("--only", default="")
A = ap.parse_args()
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
SHOTS = pathlib.Path(A.shots).resolve()
MODS = pathlib.Path(A.modules).resolve()

PAPER, PAPER2, INK, MUTE, ACCENT, RULE, WHITE = (
    "#F7F3EB", "#EEE8DD", "#211F1B", "#777168", "#C45A36", "#D9D1C5", "#FFFFFF")
LAYERS = ["Data", "API", "Interface", "AI", "Delivery"]

ICONS = json.loads(subprocess.check_output(["node", "-e", """
const s=require(process.argv[1]);const o={};
for(const k in s)if(s[k]&&s[k].path)o[s[k].slug]=s[k].path;
process.stdout.write(JSON.stringify(o))""", str(MODS / "simple-icons")]))

CSS = f"""
@font-face{{font-family:SG;src:url(file://{MODS}/@fontsource-variable/schibsted-grotesk/files/schibsted-grotesk-latin-wght-normal.woff2);font-weight:400 900}}
@font-face{{font-family:SM;src:url(file://{MODS}/@fontsource/spline-sans-mono/files/spline-sans-mono-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:SM;src:url(file://{MODS}/@fontsource/spline-sans-mono/files/spline-sans-mono-latin-500-normal.woff2);font-weight:500}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:transparent}}
body{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{font-family:SG;color:{INK};background:{PAPER};position:relative;overflow:hidden;--m:32px;width:880px;font-size:15px;line-height:1.45}}
.m .p{{--m:20px;width:400px}}
.in{{padding:0 var(--m)}}
.g{{display:grid;grid-template-columns:repeat(5,1fr)}}
.mono{{font-family:SM;font-size:11.5px;letter-spacing:.04em;text-transform:uppercase;color:{MUTE};line-height:1.4}}
.m .mono{{font-size:12px}}
.r{{border-top:1px solid {RULE}}}
.cell{{padding:12px 10px 0 10px;border-left:1px solid {RULE}}}
.cell:first-child{{padding-left:0;border-left:0}}
.t{{font-weight:650;letter-spacing:-.035em;line-height:.95}}
img{{display:block;width:100%;border:1px solid {RULE}}}
.strip .cell{{padding-bottom:22px;font-size:13.5px;line-height:1.4}}
.strip .mono{{margin-bottom:5px}}
.m .strip{{display:block}}
.m .strip .cell{{display:grid;grid-template-columns:2fr 3fr;border-left:0;border-top:1px solid {RULE};padding:9px 0;font-size:14px}}
.m .strip .cell:first-child{{border-top:0}}
.m .strip .mono{{margin:2px 0 0}}
.ink{{background:{INK};color:{PAPER}}}
.ink .mono{{color:#A8A196}}
.ink .r,.ink .cell,.ink img{{border-color:#46423B!important}}
"""

def strip(vals):
    return '<div class="g strip r">' + "".join(
        f'<div class="cell"><div class="mono">{l}</div><div>{v}</div></div>'
        for l, v in zip(LAYERS, vals)) + "</div>"

TRIM = pathlib.Path(tempfile.mkdtemp())
def shot(f, style=""):
    # The captures carry a 2-3 px window border on each edge; trim it, change nothing else.
    im = Image.open(SHOTS / f).convert("RGB"); w, h = im.size
    im.crop((4, 4, w - 4, h - 4)).save(TRIM / f)
    return f'<img src="file://{TRIM}/{f}" style="{style}">'

# ───────────────────────── hero
NUDGE = {('A', 0): -6, ('P', 0): -17}  # optical alignment to the left margin
def hero(m):
    fs, h = (228, 206) if not m else (102, 90)
    def row(w, first):
        return "".join(
            f'<div style="border-left:1px solid {RULE if i else "transparent"};height:{h}px;position:relative">'
            f'<span style="position:absolute;left:{NUDGE.get((c, i), 5) * (1 if not m else .42):.1f}px;bottom:{(0 if first else 12) if not m else (2 if first else 8)}px;'
            f'font-size:{fs}px;line-height:{h*0.86:.0f}px;height:{h*0.86:.0f}px;font-weight:640;letter-spacing:0">{c}</span></div>'
            for i, c in enumerate(w))
    labels = "".join(f'<div class="cell mono" style="padding-top:10px;{"font-size:10.5px;padding-left:5px;letter-spacing:0;padding-right:0" if m else ""}{";padding-left:0" if i==0 else ""}">{l}</div>' for i, l in enumerate(LAYERS))
    if not m:
        top = ('<div class="g" style="padding:20px 0 18px;align-items:baseline"><div style="grid-column:span 2;font-weight:600;font-size:17px;letter-spacing:-.01em">Full-Stack Developer</div>'
               '<div class="mono" style="grid-column:span 2;padding-left:10px">Issue 05, fifth semester</div><div class="mono" style="padding-left:10px">Burla, Odisha</div></div>')
        bot = ('<div class="g" style="padding:44px 0 36px"><div style="grid-column:span 3;font-size:31px;line-height:1.14;letter-spacing:-.022em;font-weight:560;padding-right:36px">I build the whole product, from the first migration to production.</div>'
               '<div style="grid-column:span 2;padding:3px 0 0 10px;font-size:15.5px">A delivery pipeline that reviews pull requests against the spec. An inbox with an agent in it. A form builder. Live polls. Each one built and deployed end to end.</div></div>')
    else:
        top = ('<div style="padding:16px 0 14px"><div style="font-weight:600;font-size:18px">Full-Stack Developer</div><div class="mono" style="margin-top:4px;display:flex;justify-content:space-between"><span>Issue 05, fifth semester</span><span>Burla, Odisha</span></div></div>')
        bot = ('<div style="padding:30px 0 28px"><div style="font-size:27px;line-height:1.15;letter-spacing:-.02em;font-weight:560">I build the whole product, from the first migration to production.</div>'
               '<div style="padding-top:16px;font-size:16px">A delivery pipeline that reviews pull requests against the spec. An inbox with an agent in it. A form builder. Live polls. Each one built and deployed end to end.</div></div>')
    return f'''<div class="p"><div class="in">{top}</div><div class="r" style="margin:0 var(--m)"></div>
<div class="in"><div class="g">{row("Ayush",1)}{row("Panda",0)}</div><div style="height:3px;background:{ACCENT}"></div><div class="g">{labels}</div>{bot}</div></div>'''

# ───────────────────────── about
def about(m):
    txt = ["PostgreSQL or MongoDB, whichever fits the data.", "Typed contracts, auth flows, rate limits and WebSocket sync.",
           "Next.js and React, from landing page to dashboard.", "RAG, agentic review, and email and calendar copilots.",
           "Background jobs, GitHub App integrations and deploys."]
    figs = [("4", "products in production"), ("23+", "projects built"), ("5th", "semester of Computer Science at VSSUT, Burla")]
    if m:
        f = "".join(f'<div style="padding:16px 12px 14px 0;{"grid-column:span 2" if i==2 else ""}"><div class="t" style="font-size:46px">{a}</div><div style="margin-top:6px;font-size:14.5px;line-height:1.35">{b}</div></div>' for i, (a, b) in enumerate(figs))
        return f'<div class="p"><div class="in" style="padding-top:8px;padding-bottom:10px"><div style="display:grid;grid-template-columns:1fr 1fr">{f}</div><div class="r" style="margin-top:8px"></div>{strip(txt).replace("strip r","strip")}</div></div>'
    f = "".join(f'<div class="cell" style="padding-top:18px;padding-bottom:26px;{"grid-column:span 3" if i==2 else ""}"><div class="t" style="font-size:58px">{a}</div><div style="margin-top:10px;line-height:1.35;max-width:210px">{b}</div></div>' for i, (a, b) in enumerate(figs))
    return f'<div class="p"><div class="in" style="padding-top:12px"><div class="g">{f}</div>{strip(txt)}</div></div>'

# ───────────────────────── projects
STEPS = [("Request", 0), ("AI clarify", 0), ("Specs, tasks", 0), ("Plan approval", 1), ("GitHub PR", 0), ("AI review", 0), ("Human approval", 1), ("Shipped", 0)]
def pipeline(m):
    sq = lambda g: f'<div style="width:13px;height:13px;background:{ACCENT if g else PAPER};border:2px solid {ACCENT if g else INK};position:relative"></div>'
    if m:
        its = "".join(f'<div style="display:flex;align-items:center;gap:10px;height:30px">{sq(g)}<span style="font-size:15px;{"font-weight:650" if g else ""}">{t}</span></div>' for t, g in STEPS)
        body = f'<div style="position:relative;columns:2;column-gap:10px">{its}</div>'
    else:
        its = "".join(f'<div>{sq(g)}<div style="margin-top:9px;font-size:13.5px;line-height:1.25;{"font-weight:650" if g else ""}">{t.replace(" ","<br>",1) if " " in t else t}</div></div>' for t, g in STEPS)
        body = f'<div style="position:relative"><div style="position:absolute;left:6px;right:{816/8-13:.0f}px;top:6px;height:1px;background:{INK}"></div><div style="display:grid;grid-template-columns:repeat(8,1fr);position:relative">{its}</div></div>'
    return f'<div class="r" style="padding:20px 0 20px">{body}<div style="margin-top:16px;font-size:13.5px;color:{MUTE}"><span style="color:{ACCENT};font-weight:650">Orange steps wait for a person.</span> Nothing ships without an explicit yes.</div></div>'

SPEC = dict(
    shipflow=["PostgreSQL, Prisma", "tRPC, GitHub App", "Next.js 16, TypeScript", "AI SDK, OpenRouter, Gemini", "Inngest, Turborepo"],
    relvion=["PostgreSQL, pgvector", "Corsair webhooks, SSE", "Next.js, TypeScript", "Gemini 2.5 Flash, Corsair MCP", "Vercel"],
    edinform=["PostgreSQL, Drizzle, Redis", "tRPC, Zod, Scalar docs", "Next.js, TypeScript", "&ndash;", "Turborepo, Vercel, Render"],
    votora=["MongoDB", "Express, Socket.io", "React, Redux", "&ndash;", "Vercel, Render"])

def head(no, cat, title, line, ts, ls, gap=18):
    return f'<div class="mono">{no} / {cat}</div><div class="t" style="font-size:{ts}px;margin-top:{gap}px">{title}</div><div style="font-size:{ls}px;line-height:1.25;letter-spacing:-.01em;margin-top:14px">{line}</div>'

def stacked(m_bg, cls, h, img, extra, spec):
    return f'<div class="p {cls}" style="{m_bg}"><div class="in" style="padding-top:18px;padding-bottom:20px">{h}</div><div style="padding-left:var(--m)">{img}</div><div class="in" style="padding-top:20px;padding-bottom:10px">{extra}{spec}</div></div>'

def shipflow(m):
    if m:
        return stacked("", "", head("01", "Product engineering", "ShipFlow AI", "From customer idea to shipped code.", 54, 19), shot("shipflow-landing.png", "border-right:0"), pipeline(1), strip(SPEC["shipflow"]))
    return f'''<div class="p"><div class="g in" style="padding-right:0;grid-template-columns:326px 1fr"><div style="padding:22px 20px 28px 0;display:flex;flex-direction:column;justify-content:space-between">
<div class="mono">01 / Product engineering</div><div><div class="t" style="font-size:70px;line-height:.9">ShipFlow<br>AI</div><div style="font-size:21px;line-height:1.25;margin-top:20px;letter-spacing:-.01em;max-width:240px">From customer idea to shipped code.</div></div></div>
{shot("shipflow-landing.png","border-width:0 0 1px 1px")}</div><div class="in"><div style="height:24px"></div>{pipeline(0)}{strip(SPEC["shipflow"])}</div></div>'''

def relvion(m):
    bg = f"background:{PAPER2}"
    if m:
        return stacked(bg, "", head("02", "AI workflows", "Relvion AI", "Email and calendar, without leaving the keyboard.", 54, 19), shot("relvion-landing.png", "border-right:0"), "", strip(SPEC["relvion"]))
    return f'''<div class="p" style="{bg}"><div style="display:grid;grid-template-columns:{32+816*.6+8:.0f}px 1fr;align-items:end;padding-top:32px">
<div style="padding-bottom:32px">{shot("relvion-landing.png","border-left:0")}</div><div style="padding:0 var(--m) 28px 26px;align-self:stretch;display:flex;flex-direction:column;justify-content:space-between"><div class="mono" style="margin-top:-10px">02 / AI workflows</div><div>
<div class="t" style="font-size:72px;line-height:.9">Relvion<br>AI</div><div style="font-size:20px;line-height:1.25;margin-top:16px;letter-spacing:-.01em">Email and calendar, without leaving the keyboard.</div></div></div></div><div class="in">{strip(SPEC["relvion"])}</div></div>'''

def edinform(m):
    bg = f"background:{WHITE};box-shadow:inset 0 0 0 1px {RULE}"
    if m:
        return stacked(bg, "", head("03", "SaaS development", "EdinForm", "Multi-step forms you can build, publish and measure.", 62, 19), shot("edinform-templates.png", "border-right:0"), "", strip(SPEC["edinform"]))
    return f'''<div class="p" style="{bg}"><div class="in"><div style="display:flex;justify-content:space-between;align-items:flex-end;padding:20px 0 26px"><div><div class="mono">03 / SaaS development</div><div class="t" style="font-size:118px;margin:20px 0 0 -6px;line-height:.86">EdinForm</div></div>
<div style="width:250px;font-size:20px;line-height:1.25;letter-spacing:-.01em;padding-bottom:4px">Multi-step forms you can build, publish and measure.</div></div>{shot("edinform-templates.png")}<div style="height:24px"></div>{strip(SPEC["edinform"])}</div></div>'''

def votora(m):
    if m:
        return stacked("", "ink", head("04", "Real-time systems", "Votora", "Live polls and quizzes that stay in sync with the room.", 72, 19), shot("votora-create-poll.png", "border-right:0"), "", strip(SPEC["votora"]))
    w = 816 / 5
    return f'''<div class="p ink"><div style="display:grid;grid-template-columns:{32+w*1.25:.0f}px 1fr"><div style="padding:22px 14px 26px var(--m);display:flex;flex-direction:column;justify-content:space-between"><div class="mono">04 / Real-time<br>systems</div>
<div style="font-size:20px;line-height:1.25;letter-spacing:-.01em">Live polls and quizzes that stay in sync with the room.</div></div><div style="padding-top:22px"><div class="t" style="font-size:150px;line-height:.8;margin:0 0 30px -8px">Votora</div>{shot("votora-create-poll.png","border-right:0;object-fit:cover;object-position:0 0;height:300px")}</div></div>
<div class="in"><div style="height:28px"></div>{strip(SPEC["votora"])}</div></div>'''

# ───────────────────────── stack
STACK = [
 ("Languages", "typescript:TypeScript javascript:JavaScript python:Python cplusplus:C++ -:SQL html5:HTML css3:CSS"),
 ("Frontend", "react:React nextdotjs:Next.js react:React_Native expo:Expo tailwindcss:Tailwind_CSS redux:Redux framer:Framer_Motion"),
 ("Backend", "nodedotjs:Node.js express:Express trpc:tRPC socketdotio:WebSockets -:REST_APIs jsonwebtokens:JWT apachekafka:Kafka"),
 ("Databases and storage", "postgresql:PostgreSQL postgresql:pgvector mongodb:MongoDB redis:Redis sqlite:SQLite supabase:Supabase firebase:Firebase prisma:Prisma drizzle:Drizzle_ORM"),
 ("AI and applied intelligence", "openai:OpenAI_API claude:Claude_API googlegemini:Gemini_API -:RAG_pipelines -:MCP"),
 ("Infrastructure and tools", "git:Git github:GitHub githubactions:GitHub_Actions docker:Docker vercel:Vercel render:Render railway:Railway turborepo:Turborepo -:Inngest"),
]
def stack(m):
    def item(s):
        k, n = s.split(":"); n = n.replace("_", " ")
        ic = f'<svg width="17" height="17" viewBox="0 0 24 24" fill="{INK}" style="flex:none"><path d="{ICONS[k]}"/></svg>' if k != "-" else f'<span style="width:17px;flex:none;display:flex;justify-content:center"><span style="width:7px;height:7px;background:{INK}"></span></span>'
        return f'<div style="display:flex;align-items:center;gap:8px;font-size:{15 if not m else 15.5}px;white-space:nowrap;height:32px">{ic}{n}</div>'
    rows = ""
    for i, (t, its) in enumerate(STACK):
        its = "".join(item(s) for s in its.split())
        lab = f'<span class="mono" style="display:inline-block;width:{28 if not m else 30}px">{i+1:02d}</span>'
        line = "border-top:0" if i == 0 else ""
        if m:
            rows += f'<div class="r" style="padding:14px 0 12px;{line}"><div style="font-weight:620;font-size:17px;margin-bottom:6px">{lab}{t}</div><div style="display:grid;grid-template-columns:1fr 1fr">{its}</div></div>'
        else:
            rows += f'<div class="r" style="display:grid;grid-template-columns:{816*.325:.0f}px 1fr;padding:15px 0 13px;{line}"><div style="font-weight:620;font-size:16px;line-height:32px;white-space:nowrap">{lab}{t}</div><div style="display:grid;grid-template-columns:repeat(4,1fr)">{its}</div></div>'
    return f'<div class="p"><div class="in" style="padding-top:6px;padding-bottom:8px">{rows}</div></div>'

# ───────────────────────── closing
def closing(m):
    w = [("Internships", "Software engineering roles where I can contribute to real codebases."),
         ("Freelance", "Full-stack builds, API integrations and AI-powered features."),
         ("Open source", "Collaboration on projects with an interesting problem in them.")]
    if m:
        c = "".join(f'<div class="{"r" if i else ""}" style="padding:12px 0"><div style="font-weight:650;font-size:17px">{a}</div><div style="font-size:15.5px;margin-top:2px">{b}</div></div>' for i, (a, b) in enumerate(w))
        return f'<div class="p"><div class="in" style="padding-top:34px;padding-bottom:16px"><div class="t" style="font-size:52px;line-height:.98">Bring me the problem. I&rsquo;ll start with the schema.</div><div style="height:3px;background:{ACCENT};margin:36px 0 6px"></div>{c}</div></div>'
    c = "".join(f'<div class="cell" style="padding-top:14px;padding-right:26px"><div style="font-weight:650;font-size:17px">{a}</div><div style="margin-top:4px">{b}</div></div>' for a, b in w)
    return f'<div class="p"><div class="in" style="padding-top:52px;padding-bottom:34px"><div class="t" style="font-size:84px;margin-left:-4px">Bring me<br>the problem.<br>I&rsquo;ll start with<br>the schema.</div><div style="height:3px;background:{ACCENT};margin-top:56px"></div><div style="display:grid;grid-template-columns:repeat(3,1fr)">{c}</div></div></div>'

# ───────────────────────── small type: section headings and buttons
HEADS = dict(about=("About", ""), work=("Selected work", "4"), more=("More builds", "19+"), stack=("Technical index", ""),
             highlights=("Highlights", ""), writing=("Writing", "4"), github=("On GitHub", ""))
def heading(t, n, dark):
    c, g = ("#F0EBE1", "#9A9388") if dark else (INK, MUTE)
    sup = f'<span style="font-family:SM;font-size:14px;letter-spacing:0;font-weight:400;color:{g};margin-left:7px;position:relative;top:-15px">{n}</span>' if n else ""
    return f'<div class="p" style="width:max-content;background:none;color:{c};font-size:36px;font-weight:640;letter-spacing:-.035em;line-height:46px;height:46px;white-space:nowrap;padding-right:3px">{t}{sup}</div>'

BTN = dict(portfolio="Portfolio", resume="R&eacute;sum&eacute;", linkedin="LinkedIn", github="GitHub", x="X", hashnode="Hashnode", email="Email",
           live="Open live app", case="Case study", code="Source", demo="Watch demo", docs="API docs", poll="Try a sample poll")
SOLID = {"portfolio", "live", "email"}
def button(k, t):
    s = f"background:{INK};color:{PAPER};border:1px solid {INK}" if k != "live" else f"background:{ACCENT};color:#fff;border:1px solid {ACCENT}"
    if k not in SOLID: s = f"background:{PAPER};color:{INK};border:1px solid {RULE}"
    if k in ("portfolio", "email"): s = f"background:{INK};color:{PAPER};border:1px solid #6B655B"
    return f'<div class="p" style="width:max-content;{s};font-size:14.5px;font-weight:600;height:36px;line-height:33px;padding:0 15px;text-align:center;white-space:nowrap">{t}</div>'

jobs = []
for n, f in dict(hero=hero, about=about, stack=stack, closing=closing).items():
    jobs += [(n, f(0), "svg", ""), (n + "-mobile", f(1), "svg", "m")]
for n, f in dict(shipflow=shipflow, relvion=relvion, edinform=edinform, votora=votora).items():
    jobs += [(n, f(0), "webp", ""), (n + "-mobile", f(1), "webp", "m")]
for k, (t, n) in HEADS.items():
    jobs += [(f"heading-{k}", heading(t, n, 0), "svg", ""), (f"heading-{k}-dark", heading(t, n, 1), "svg", "")]
jobs += [(f"link-{k}", button(k, t), "svg", "") for k, t in BTN.items()]

def main():
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp); b = pw.chromium.launch(); page = b.new_page(device_scale_factor=2)
        for name, html, kind, cls in jobs:
            if A.only and not re.search(A.only, name): continue
            f = tmp / "p.html"
            f.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}@page{{margin:0}}</style><body class="{cls}">{html}</body>')
            page.goto(f"file://{f}"); page.evaluate("document.fonts.ready")
            over = page.evaluate("""()=>{const p=document.querySelector('.p'),r=p.getBoundingClientRect();
              return [...p.querySelectorAll('.cell,.cell *')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth).map(e=>e.textContent)}""")
            if over: print("  overflow", name, over)
            r = page.locator(".p").bounding_box(); w, h = -(-r["width"] // 4) * 4, -(-r["height"] // 4) * 4  # whole PDF points
            page.add_style_tag(content=f".p{{width:{w}px!important;height:{h}px!important}}")
            if kind == "webp":
                Image.open(io.BytesIO(page.locator(".p").screenshot())).convert("RGB").save(OUT / f"{name}.webp", quality=88, method=6)
            else:
                page.pdf(path=str(tmp / "p.pdf"), width=f"{w}px", height=f"{h}px", print_background=True, page_ranges="1")
                subprocess.run(["pdftocairo", "-svg", str(tmp / "p.pdf"), str(tmp / "p.svg")], check=True)
                s = (tmp / "p.svg").read_text()
                s = re.sub(r'(<svg[^>]*?) width="[^"]*" height="[^"]*"', rf'\1 width="{w:.0f}" height="{h:.0f}"', s, count=1)
                s = re.sub(r"(\d+\.\d{3})\d+", r"\1", s)
                (OUT / f"{name}.svg").write_text(s)
            print(name, int(w), int(h), (OUT / f"{name}.{kind}").stat().st_size // 1024, "KB")
        b.close()
main()
