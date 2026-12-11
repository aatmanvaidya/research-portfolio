"""Copy and compress every image and video the site uses into static/media/.

Sources live outside this repo (other project folders, the external research drive, files fetched
earlier from Hugging Face and GitHub). The output in static/media/ is committed, so the site builds
without any of them. Re-run only when you want to refresh or add media:

    cd scripts && uv run python build_media.py            # everything
    uv run python build_media.py --only india tv          # some groups

Groups: india, europe, tv, tools, people. Missing sources are reported and skipped.
The india group writes static/betting/india/ (a copy of the published blog), not static/media/.
"""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

from PIL import Image, ImageSequence

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "static" / "media"
DATA = ROOT / "src" / "lib" / "data"

HOME = Path.home()
CODE = HOME / "Aatman" / "code"
DRIVE = Path("/Volumes/Aatman/research/betting apps")
# Folder holding the CNN frames and Tattle images fetched for this site (set by --fetched).
FETCHED: Path | None = None


def webp(src: Path, dest: Path, max_side: int = 1400, quality: int = 80) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src)
    if getattr(im, "is_animated", False):
        frames, durations = [], []
        for fr in ImageSequence.Iterator(im):
            f = fr.convert("RGBA")
            f.thumbnail((max_side, max_side))
            frames.append(f)
            durations.append(fr.info.get("duration", 80))
        frames[0].save(dest, save_all=True, append_images=frames[1:], duration=durations, loop=0, quality=quality)
        return
    im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
    im.thumbnail((max_side, max_side))
    im.save(dest, quality=quality, method=6)


# The India act is the published blog (aatmanvaidya.github.io/betting-apps-blog). The data, text, charts
# and flow are kept as published; the look is changed to match the rest of the portfolio: the site
# header, a plain story head with the paper title, the Fiery Ocean palette (Coolors 780000 c1121f fdf0d5
# 003049 669bbc), Mukta and Atkinson Hyperlegible served from assets/fonts/ instead of Google Fonts,
# and flat cards instead of the hand-drawn, lottery-ticket styling. Hindi kicker lines are dropped
# (the site's UI is in English); Hindi inside ad text and quotes stays, with its translations.
INDIA_TITLE = "Quantifying the Illicit Ecosystem of Betting Apps in India"
INDIA_TOP = """<header id="pf-top"><a class="mark" href="../../"><span class="name">Aatman Vaidya</span><span class="sub">Research portfolio</span></a><nav aria-label="Site"><a href="../../#harm">Platforms and harm</a><a href="../../#safety">Human–AI safety</a><a href="../../#tools">Tools</a><a href="../../#pubs">Publications</a></nav></header>"""
INDIA_HERO = """<header class="hero pf-hero wrap" aria-labelledby="h1">
  <div class="pf-grid">
    <div class="pf-words">
      <p class="pf-kicker"><a href="../">Gambling ads</a> · India</p>
      <h1 id="h1">{title}</h1>
      {dek}
      {by}
      <div class="pf-stamps"><span class="pf-stamp">ICWSM 2026</span><span class="pf-stamp award"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="6"/><path d="M15.48 12.89 17 22l-5-3-5 3 1.52-9.11"/></svg>Best Paper Runner-Up</span></div>
    </div>
    <figure class="pf-art">
      <img src="assets/ads/aviator_97.webp" alt="A crash-game betting ad: a red plane and the line 97% players win every day" width="500" height="500">
      <figcaption>An ad from Meta’s Ad Library that ran for two days in May 2025. In English in the original.</figcaption>
    </figure>
  </div>
  {tally}
</header>
"""
INDIA_END = """<nav id="pf-end" aria-label="Keep reading"><p>Keep reading</p><a href="../" style="--c:#ef233c"><b>Overview</b><span>Gambling Ads in India, Europe and on US Television</span></a><a href="../europe/" style="--c:#e63946"><b>EU and UK</b><span>Auditing Gambling Ads on Meta in the EU and the UK</span></a><a href="../tv/" style="--c:#00509d"><b>US television</b><span>Prediction Markets on US Cable News</span></a></nav>"""
# Blog colours -> Fiery Ocean and the site's inks. Applied to the CSS, the inline drawings and the chart code.
INDIA_COLOURS = {
    "#F3EADA": "#fdf0d5", "#E9DCC4": "#f7e4bf", "#FFFBF2": "#fffdf8", "#FCFAF4": "#fffdf8", "#F6E6D6": "#fbe4bd",
    "#231E1A": "#15181c", "#5B5148": "#464c55", "#8D8173": "#686e78", "#CDBDA3": "#e6d5b3",
    "#BE3226": "#c1121f", "#2C3F94": "#003049", "#D8860A": "#b5651d", "#C3336C": "#780000", "#FBEBDF": "#fbe4bd",
}
INDIA_CSS = """<style>
:root{--paper:#fdf0d5;--paper-2:#f7e4bf;--card:#fffdf8;--ink:#15181c;--ink-2:#464c55;--ink-3:#686e78;--rule:#e6d5b3;
--red:#c1121f;--blue:#003049;--marigold:#b5651d;--haldi:#f4c76b;--rani:#780000;
--f-display:'Mukta',system-ui,sans-serif;--f-body:'Atkinson Hyperlegible','Mukta',system-ui,sans-serif;
--f-ui:'Mukta',system-ui,sans-serif;--f-num:'Mukta',system-ui,sans-serif;--f-hand:'Mukta',system-ui,sans-serif}
html{font-size:100%}
body{background-image:none;font-size:1.125rem;line-height:1.6}
@media (max-width:640px){body{font-size:1.0625rem;line-height:1.58}}
::selection{background:rgba(193,18,31,.18)}
h1,h2,h3,h4{font-weight:800;letter-spacing:-.015em}
h2.chap{font-size:clamp(1.85rem,4vw,2.6rem);line-height:1.1;margin-bottom:1.1rem}
h3.sub{font-size:clamp(1.3rem,2.2vw,1.6rem);font-weight:700;line-height:1.2;margin:2.6rem 0 .8rem}
.kicker{font:700 .8rem/1.2 var(--f-ui);letter-spacing:.1em;color:var(--rani)}
.lede{font-size:1.2em;line-height:1.55}
.dropcap::first-letter{float:none;font:inherit;color:inherit;margin:0;line-height:inherit}
mark{background:color-mix(in oklab,var(--red) 20%,white);color:#5c0a12;font-weight:700;padding:1px 6px;border-radius:4px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.chip{font-weight:600;border-radius:4px;background:var(--card);border-color:var(--rule)}
.chip.r{background:color-mix(in oklab,var(--red) 14%,white);border-color:color-mix(in oklab,var(--red) 32%,white)}
.chip.o{background:color-mix(in oklab,#669bbc 18%,white);border-color:color-mix(in oklab,#669bbc 42%,white)}
.topbar{background:rgba(253,240,213,.94)}
.topbar .t{font:800 1rem/1 var(--f-display)}
.srcc,.crashbox,.sim,.profile,.linkwrap,.chat,.distress,.findings article{border:1px solid var(--rule);border-radius:12px;box-shadow:none;transform:none!important}
.srcc,.findings article{background:#fff;border-top:5px solid var(--red)}
.distress{border-left:6px solid var(--red)}
.srcc .tag{border-radius:4px}
.phone,.igphone{box-shadow:0 18px 36px -26px rgba(0,48,73,.6);transform:none!important;border-width:2px}
.pv .pimg,.linkinfo .thumb,.poster{transform:none!important}
.poster::before{display:none}
.graph{background-image:none;background-color:var(--card)}
.sim canvas{border:1px solid var(--rule);border-radius:6px}
.hist{border-bottom:1px solid var(--rule)}
.crashbox .foot{border-top:1px solid var(--rule)}
.seg{border:1px solid var(--rule)}
.lb-in{border:1px solid var(--rule);border-radius:12px}
.arrowline{font:600 1rem/1 var(--f-ui);letter-spacing:.02em}
.distress .small p,.phone .pcap,.bub small{font-style:italic}
#pf-top{display:flex;align-items:center;justify-content:space-between;gap:.6rem 2rem;flex-wrap:wrap;max-width:76rem;margin:0 auto;padding:1rem clamp(1.25rem,4vw,2.5rem);font-family:var(--f-ui);position:relative;z-index:60}
#pf-top .mark{display:flex;align-items:baseline;gap:.6rem;text-decoration:none;color:var(--ink)}
#pf-top .name{font-weight:800;font-size:1.12rem;letter-spacing:-.01em}
#pf-top .sub{font-size:.85rem;color:var(--ink-3)}
#pf-top nav{display:flex;flex-wrap:wrap;gap:.3rem 1.6rem;font-size:.92rem;font-weight:600}
#pf-top nav a{color:var(--ink-2);text-decoration:none}
#pf-top nav a:hover{color:var(--ink);text-decoration:underline}
@media (max-width:52rem){#pf-top nav{display:none}}
@media (max-width:26rem){#pf-top .sub{display:none}}
.hero.pf-hero{text-align:left;padding-block:clamp(1.5rem,4vw,3rem) clamp(1.5rem,3vw,2.5rem)}
.pf-grid{max-width:72rem;margin:0 auto;display:grid;gap:2rem;align-items:center}
@media (min-width:62rem){.pf-grid{grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr)}}
.pf-kicker{font:700 .8rem/1.2 var(--f-ui);letter-spacing:.1em;text-transform:uppercase;color:var(--rani);margin:0}
.pf-kicker a{color:inherit;text-decoration:none}
.pf-kicker a:hover{text-decoration:underline}
.pf-hero h1{font:800 clamp(2.1rem,4.8vw,3.5rem)/1.05 var(--f-display);letter-spacing:-.025em;margin:.5rem 0 1rem;color:var(--ink)}
.pf-hero .dek{margin:0 0 1rem;max-width:38rem;font-size:clamp(1.1rem,1.6vw,1.25rem);line-height:1.55;color:var(--ink-2)}
.pf-hero .by{font:500 .95rem/1.4 var(--f-ui)}
.pf-stamps{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.9rem}
.pf-stamp{display:inline-flex;align-items:center;gap:.35em;font:650 .8rem/1 var(--f-ui);color:#780000;background:color-mix(in oklab,#780000 9%,white);border-radius:999px;padding:.42em .75em .36em}
.pf-stamp.award{color:#8a5a00;background:#fff3d1}
.pf-stamp svg{width:1.1em;height:1.1em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.pf-art{margin:0;justify-self:center;width:min(100%,21rem)}
.pf-art img{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--rule);box-shadow:0 22px 44px -28px rgba(0,48,73,.6)}
.pf-art figcaption{font:500 .85rem/1.4 var(--f-ui);color:var(--ink-3);margin-top:.6rem}
.pf-hero .tally{max-width:72rem;justify-content:flex-start;margin:2.4rem auto 0;padding-top:1.4rem;border-top:1px solid var(--rule);gap:1rem 3rem}
.pf-hero .tally div{text-align:left;max-width:15rem}
.pf-hero .tally .ic{margin:0 0 .45rem}
#pf-end{max-width:72rem;margin:1rem auto 4rem;padding:2rem clamp(1.25rem,4vw,2.5rem) 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1rem;font-family:var(--f-ui)}
#pf-end p{grid-column:1/-1;margin:0;font:700 .8rem/1.2 var(--f-ui);letter-spacing:.1em;text-transform:uppercase;color:var(--rani)}
#pf-end a{display:block;padding:1rem 1.1rem;background:#fff;border:1px solid var(--rule);border-top:5px solid var(--c);border-radius:12px;text-decoration:none;color:var(--ink)}
#pf-end a:hover span{text-decoration:underline}
#pf-end b{display:block;font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3);margin-bottom:.3rem}
#pf-end span{display:block;font-weight:700;font-size:1.05rem;line-height:1.25}
</style>"""
# Font files copied from node_modules (run `pnpm install` first) into assets/fonts/.
INDIA_FONTS = [("mukta", w, "normal") for w in (400, 500, 600, 700, 800)] + [
    ("atkinson-hyperlegible", w, st) for w in (400, 700) for st in ("normal", "italic")
]
INDIA_SUBSETS = ("latin", "latin-ext", "devanagari")


def _india_fonts(out: Path) -> str:
    """Copy the woff2 files the page needs and return @font-face rules pointing at them."""
    import re

    rules = []
    (out / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
    for pkg, weight, style in INDIA_FONTS:
        css = (ROOT / "node_modules" / "@fontsource" / pkg / f"{weight}{'-italic' if style == 'italic' else ''}.css").read_text()
        for block in re.findall(r"/\* ([a-z0-9-]+) \*/\s*(@font-face \{.*?\})", css, re.S):
            name, body = block
            subset = name[len(pkg) + 1 : -len(f"-{weight}-{style}")]
            if subset not in INDIA_SUBSETS:
                continue
            file = f"{name}.woff2"
            shutil.copy(ROOT / "node_modules" / "@fontsource" / pkg / "files" / file, out / "assets" / "fonts" / file)
            body = re.sub(r"src: [^;]+;", f"src: url(assets/fonts/{file}) format('woff2');", body)
            rules.append(re.sub(r"\s+", " ", body))
    return "<style>" + "\n".join(rules) + "</style>"


def _sub(html: str, old: str, new: str, count: int | None = None) -> str:
    """Replace text in the blog render, failing loudly if the blog has changed under us."""
    n = html.count(old)
    if n == 0 or (count is not None and n != count):
        raise SystemExit(f"india: expected {count or 'some'} of {old[:60]!r} in the render, found {n}")
    return html.replace(old, new)


def group_india() -> None:
    import re
    import subprocess

    blog = CODE / "betting-apps-blog"
    html = subprocess.run(
        ["uv", "run", "python", "-c",
         "import sys; sys.path.insert(0, 'src'); from betting_apps_blog.build import render_document; "
         "sys.stdout.write(render_document())"],
        cwd=blog, capture_output=True, text=True, check=True,
    ).stdout
    # The published build masks private page names and drops phone numbers; refuse to copy anything else.
    def guard(h: str) -> None:
        if "Spurdha" in h or re.search(r"(?<!\d)[6-9]\d{9}(?!\d)", h):
            raise SystemExit("india: unmasked page name or phone number in the render; not copied")

    guard(html)
    out = ROOT / "static" / "betting" / "india"
    if out.exists():
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)

    # Fonts: drop Google Fonts, serve Mukta and Atkinson Hyperlegible from assets/fonts/.
    html = re.sub(r'<link rel="preconnect"[^>]*>\s*', "", html)
    html = re.sub(r'<link href="https://fonts\.googleapis\.com[^>]*>\s*', "", html)
    html = html.replace("Kalam, cursive", "Mukta, sans-serif")
    html = html.replace('Teko, Khand, "Arial Narrow", sans-serif', "Mukta, sans-serif")
    html = html.replace('Khand, "Arial Narrow", sans-serif', "Mukta, sans-serif")
    html = re.sub(r'font-family="[^"]*"', 'font-family="Mukta,sans-serif"', html)

    # Title, top bar and story head.
    html = re.sub(r"<title>[^<]*</title>", f"<title>{INDIA_TITLE} · Aatman Vaidya</title>", html, count=1)
    html = _sub(html, '<span class="t">The Ecosystem of <span>Betting Apps</span> in India</span>',
                f'<span class="t">{INDIA_TITLE}</span>', 1)
    h0 = html.index("<!-- ================= HERO")
    h1 = html.index("<!-- ================= INTRO")
    hero = html[h0:h1]
    dek = re.search(r'<p class="dek">.*?</p>', hero, re.S).group(0)
    by = re.search(r'<p class="by">.*?</p>', hero, re.S).group(0)
    tally = hero[hero.index('<div class="tally">') : hero.rindex("</header>")].rstrip()
    html = html[:h0] + INDIA_HERO.format(title=INDIA_TITLE, dek=dek, by=by, tally=tally) + "\n" + html[h1:]

    # English-only kickers; no hand-drawn wobble; the site palette.
    html = re.sub(r'<span class="hi" lang="hi">[^<]*</span>', "", html)
    html = re.sub(r' filter="url\(#(?:wob|wobS|stampInk)\)"', "", html)
    html = re.sub(r"\.attr\('filter', 'url\(#wob\)'\)", "", html)
    for old, new in INDIA_COLOURS.items():
        html = re.sub(re.escape(old) + r"(?![0-9A-Fa-f])", new, html, flags=re.I)
    html = html.replace("rgba(190,50,38,.16)", "rgba(193,18,31,.14)")

    # Overrides go after the blog's stylesheet so they win; the header and keep-reading block wrap the page.
    css_end = html.index("</style>", html.index("--f-display:")) + len("</style>")
    html = html[:css_end] + _india_fonts(out) + INDIA_CSS + html[css_end:]
    body = html.index("<body>") + len("<body>")
    html = html[:body] + INDIA_TOP + html[body:]
    html = _sub(html, "</main>", "</main>\n" + INDIA_END, 1)
    guard(html)

    (out / "index.html").write_text(html, encoding="utf-8")
    for sub in ("ads", "cat", "ig", "video"):
        shutil.copytree(blog / "site" / "assets" / sub, out / "assets" / sub)
    shutil.copy(blog / "site" / "assets" / "manifest.json", out / "assets" / "manifest.json")
    print(f"india: copied the blog ({len(html):,} bytes of HTML) to static/betting/india/")


# More creatives for the EU/UK act, chosen by looking through the media folders with the delivery tables:
# the same picture run in several ads, ads delivered in countries with bans, and synthetic celebrity
# likenesses (shown as stills only, labelled on the page). Page names never leave this script.
EUROPE_STILLS = [
    "4135074126773680",  # Coral, UK: same image in six ads
    "2740544539614309",  # bwin, Spain: same image in eight open-targeted ads
    "727855305828705",  # NetBetNews.it, Italy
    "1911628112782346",  # bwin.tv, Italy
    "998777971395448",  # "Bonus di benvenuto", Italy
    "572160782633617",  # bwin.tv, Belgium
    "1472753031095687",  # Dutch casino brand, Belgium
    "1477128230271689",  # online slots, France
    "1246052424159339",  # synthetic likeness, "Amazon slots", Italy
    "905400228859270",  # synthetic likeness, "Amazon Casino", Italy
]
# (ad, start second, length): short muted clips; the poster is the first frame.
EUROPE_CLIPS = [
    ("1491690035264005", 0, 15),  # slot video run by 17 UK advertiser networks
    ("1230401368686724", 66, 12),  # streamer promoting an online casino, France
    ("819838667780344", 8, 12),  # bwin.tv, Italy
    ("3184155851786825", 4, 8),  # synthetic likeness of a footballer, crash game
]


def clip(src: Path, dest: Path, start: float, length: float, width: int = 360, crf: int = 30) -> None:
    """Re-encode part of a video as a small muted H.264 mp4 (PyAV), plus a webp poster of its first frame."""
    from fractions import Fraction

    import av

    dest.parent.mkdir(parents=True, exist_ok=True)
    with av.open(str(src)) as inp:
        vs = inp.streams.video[0]
        rate = vs.average_rate or 25
        out = av.open(str(dest), "w", options={"movflags": "faststart"})
        st = out.add_stream("libx264", rate=rate)
        w, h = vs.codec_context.width, vs.codec_context.height
        st.width, st.height = width, int(round(h * width / w / 2) * 2)
        st.pix_fmt = "yuv420p"
        st.options = {"crf": str(crf), "preset": "slow"}
        poster, n = None, 0
        tb = Fraction(1) / Fraction(rate)
        for fr in inp.decode(vs):
            t = float(fr.pts * vs.time_base) if fr.pts is not None else 0.0
            if t < start:
                continue
            if t > start + length:
                break
            if poster is None:
                poster = fr.to_image()
            fr = fr.reformat(width=st.width, height=st.height, format="yuv420p")
            fr.pts, fr.time_base, n = n, tb, n + 1
            for pk in st.encode(fr):
                out.mux(pk)
        for pk in st.encode():
            out.mux(pk)
        out.close()
    if poster is not None:
        poster.thumbnail((width * 2, width * 2))
        poster.save(dest.with_suffix(".webp"), quality=80, method=6)


def europe_paths(ids: set[str]) -> dict[str, Path]:
    """ad id -> creative file, from ad-delivery's media index if present, else by walking the drive."""
    index = CODE / "ad-delivery" / "analyse" / "_data" / "paper_review" / "media_index.parquet"
    if index.exists():
        import pandas as pd

        df = pd.read_parquet(index)
        df = df[df.ad_id.isin(ids)]
        return {r.ad_id: Path(r.path) for r in df.itertuples()}
    found = {}
    for root in (DRIVE / "meta_ads_eu" / "eu_ads_media_download", DRIVE / "meta_ads_uk" / "uk_ads_media_download"):
        for f in root.rglob("*"):
            if f.stem in ids:
                found.setdefault(f.stem, f)
    return found


def group_europe() -> None:
    import duckdb

    if not DRIVE.exists():
        print(f"europe: missing {DRIVE}, skipped")
        return
    found = europe_paths(set(EUROPE_ADS) | set(EUROPE_STILLS) | {c[0] for c in EUROPE_CLIPS})
    for a in EUROPE_STILLS:
        if a in found:
            webp(found[a], STATIC / "europe" / f"{a}.webp", max_side=720)
        else:
            print(f"europe: missing {a}")
    for a, start, length in EUROPE_CLIPS:
        if a in found:
            clip(found[a], STATIC / "europe" / f"{a}.mp4", start, length)
        else:
            print(f"europe: missing clip {a}")
    con = duckdb.connect()
    ids = ",".join(f"'{a}'" for a in EUROPE_ADS)
    meta = con.sql(
        f"""select regexp_replace(ad_id, '^[a-z]+_', '') as id, collection as region, page_name as page,
            main_country as country, reach_reported as reach, male_share as male, share_18_24 as young,
            cat_sports_betting as sports, cat_casino as casino, cat_lottery as lottery, start
            from '{CODE}/ad-delivery/analyse/_data/ads.parquet'
            where regexp_replace(ad_id, '^[a-z]+_', '') in ({ids}) and in_sample"""
    ).df()
    out = []
    for _, r in meta.iterrows():
        if r.id not in found or any(o["id"] == r.id for o in out):
            continue
        webp(found[r.id], STATIC / "europe" / f"{r.id}.webp", max_side=720)
        out.append(
            dict(id=r.id, region=r.region, page=r.page, country=r.country, reach=int(r.reach),
                 male=round(float(r.male), 3), young=round(float(r.young), 3), sports=bool(r.sports),
                 casino=bool(r.casino), lottery=bool(r.lottery), start=str(r.start)[:10])
        )
    out.sort(key=lambda x: -x["male"])
    (DATA / "europe_ads.json").write_text(json.dumps(out, indent=1))
    print(f"europe: {len(out)} ads, {len(EUROPE_STILLS)} stills, {len(EUROPE_CLIPS)} clips")


def group_tv() -> None:
    """CNN frames fetched from the HF dataset with HTTP range requests (scripts/tarfetch.py)."""
    if FETCHED is None:
        print("tv: pass --fetched <dir> holding cnn_frames/ and cnn_probe/picks.json; skipped")
        return
    picks = json.loads((FETCHED / "cnn_probe" / "picks.json").read_text())
    out = []
    for p in picks:
        name = p["path"].split("/")[-1]
        src = FETCHED / "cnn_frames" / name
        if not src.exists():
            continue
        stem = name.removesuffix(".jpg")
        webp(src, STATIC / "tv" / f"{stem}.webp", max_side=720, quality=82)
        out.append(dict(id=stem, date=p["date"], show=p["show"], seconds=p["seconds"], context=p["ctx"],
                        placements=p["placements"], platforms=p["platforms"], text=p["visible_text"]))
    out.sort(key=lambda x: x["date"])
    (DATA / "tv_frames.json").write_text(json.dumps(out, indent=1))
    print(f"tv: {len(out)} frames")


TOOLS = {
    "u_HeroIllustration.gif": "uli-hero.webp", "u_Uli-input-2.png": "uli-metadata.webp",
    "u_Uli-new-features-2025.png": "uli-settings.webp", "u_Uli_workshop.jpg": "uli-workshop.webp",
    "u_patched_quilt.png": "uli-quilt.webp", "u_quilting_viz.png": "uli-quilting.webp",
    "u_machine_moodboard.png": "uli-machine.webp", "u_uli_slur_redaction.gif": "uli-redaction.webp",
    "w_dau-illustration.jpg": "dau-illustration.webp", "w_deepfake_types.png": "dau-types.webp",
    "w_WOAH-Award.jpg": "woah-award.webp", "w_ml-commons-report-hero.png": "mlcommons-report.webp",
    "w_casestudy-mlcommons.png": "mlcommons-casestudy.webp", "w_social-preview.jpg": "ai-safety-social.webp",
    "w_similarity_demo.jpg": "feluda-similarity.webp", "w_silencing-impact-illustration.png": "uli-silencing.webp",
    "w_speak.png": "uli-speak.webp", "w_blog-ai-safety-label-count-breakdown.png": "ai-safety-labels.webp",
}


def group_tools() -> None:
    if FETCHED is None:
        print("tools: pass --fetched <dir> holding tattle/; skipped")
        return
    for src, dest in TOOLS.items():
        p = FETCHED / "tattle" / src
        if p.exists():
            webp(p, STATIC / "tools" / dest, max_side=1400)
        else:
            print(f"tools: missing {src}")
    print("tools: done")


def group_people() -> None:
    pic = CODE / "aatmanvaidya.github.io" / "assets" / "img" / "prof_pic.jpg"
    if pic.exists():
        webp(pic, STATIC / "people" / "aatman.webp", max_side=640, quality=84)
        print("people: headshot")


GROUPS = {"india": group_india, "europe": group_europe, "tv": group_tv, "tools": group_tools, "people": group_people}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", choices=list(GROUPS))
    ap.add_argument("--fetched", help="scratch folder with fetched CNN frames and Tattle images")
    a = ap.parse_args()
    FETCHED = Path(a.fetched) if a.fetched else None
    for name in a.only or GROUPS:
        GROUPS[name]()
