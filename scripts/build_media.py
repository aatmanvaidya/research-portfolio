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

from india_sketches import refresh_india_sketches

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
INDIA_PAPER_URL = "https://aatmanvaidya.github.io/assets/papers/betting_apps.pdf"
INDIA_GITHUB_URL = "https://github.com/aatmanvaidya/Quantifying-the-Illicit-Ecosystem-of-Betting-Apps-in-India"
INDIA_FILE_ICON = '<svg class="pf-ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/></svg>'
INDIA_SCHOLAR_ICON = '<svg class="pf-ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M5.242 13.769L0 9.5 12 0l12 9.5-5.242 4.269C17.548 11.249 14.978 9.5 12 9.5c-2.977 0-5.548 1.748-6.758 4.269zM12 10a7 7 0 1 0 0 14 7 7 0 0 0 0-14z"/></svg>'
INDIA_GH_ICON = '<svg class="pf-ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>'
INDIA_BACK_ICON = '<svg class="pf-ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 19-7-7 7-7"/><path d="M19 12H5"/></svg>'
INDIA_TOP = (
    '<header id="pf-top">'
    '<a class="mark" href="../../"><span class="name">Aatman Vaidya</span><span class="sub">Research portfolio</span></a>'
    '<nav aria-label="Site">'
    f'<a class="pf-back" href="../../" aria-label="All projects">{INDIA_BACK_ICON}<span>All projects</span></a>'
    '<span class="pf-dirs">'
    '<a href="../../#harm">Platforms &amp; harm</a>'
    '<a href="../../#safety">Human–AI safety</a>'
    '<a href="../../#tools">Tools</a>'
    '<a href="../../#pubs">Publications</a>'
    '</span>'
    '<span class="pf-ext">'
    f'<a href="https://aatmanvaidya.github.io/assets/cv.pdf" title="CV (PDF)">{INDIA_FILE_ICON}<span>CV</span></a>'
    f'<a href="https://scholar.google.com/citations?user=ohaxgwoAAAAJ" title="Google Scholar">{INDIA_SCHOLAR_ICON}<span class="pf-lbl">Scholar</span></a>'
    f'<a href="https://github.com/aatmanvaidya" title="GitHub">{INDIA_GH_ICON}<span class="pf-lbl">GitHub</span></a>'
    '</span>'
    '</nav>'
    '</header>'
    '<nav class="pf-acts" aria-label="Betting and gambling: three acts">'
    '<a class="all" href="../">Betting &amp; gambling</a>'
    '<ol>'
    '<li><a href="index.html" aria-current="page"><span class="num n">1</span><span class="l">India<small>ads, Instagram, app reviews</small></span></a></li>'
    '<li><a href="../europe/"><span class="num n">2</span><span class="l">Europe &amp; UK<small>who Meta delivers to</small></span></a></li>'
    '<li><a href="../tv/"><span class="num n">3</span><span class="l">US television<small>odds on the news</small></span></a></li>'
    '</ol>'
    '</nav>'
)
INDIA_HERO = """<header class="hero pf-hero wrap" aria-labelledby="h1">
  <div class="pf-grid">
    <div class="pf-words">
      <p class="pf-kicker">Act one · India</p>
      <h1 id="h1">{title}</h1>
      {dek}
      {by}
      <div class="pf-stamps"><span class="pf-stamp">ICWSM 2026</span><span class="pf-stamp award"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="6"/><path d="M15.48 12.89 17 22l-5-3-5 3 1.52-9.11"/></svg>Best Paper Runner-Up</span></div>
      <div class="pf-actions"><a class="pf-act-btn" href="{paper_url}">{file_icon}<span>Read the paper</span></a><a class="pf-act-btn" href="{github_url}">{gh_icon}<span>GitHub &amp; dataset</span></a></div>
    </div>
    <figure class="pf-art">
      <div class="pf-ink-card">
        <img src="assets/ads/aviator_97.webp" alt="A crash-game betting ad: a red plane and the line 97% players win every day" width="500" height="500">
      </div>
      <figcaption>An ad from Meta’s Ad Library that ran for two days in May 2025. In English in the original.</figcaption>
    </figure>
  </div>
  {tally}
</header>
"""
INDIA_READING = """<nav class="pf-reading" aria-label="On this page">
  <div class="pf-reading-inner"><a class="pf-all-projects" href="../../">← All projects</a><div class="pf-chapters">
    <a href="#pf-summary">Key findings</a><a href="#pitch">Ads</a><a href="#faces">Deepfakes</a><a href="#organic">Instagram</a><a href="#links">Recruitment</a><a href="#harm">User reviews</a><a href="#methods">Methodology</a>
  </div><button type="button" id="pf-pause" aria-pressed="false">Pause motion</button></div>
  <div class="pf-progress" aria-hidden="true"><i></i></div>
</nav>
<section id="pf-summary" class="wrap pf-summary" aria-label="Research at a glance">
  <div><p class="pf-kicker">Key findings</p><ul><li>99.4% of the relevant annotated Meta ads frame betting as easy money.</li><li>Promotional content and one-star reviews reveal a mismatch between recruitment promises and reported experiences, including blocked withdrawals and financial loss.</li><li>Short-lived ads, disguised app listings and off-platform pathways complicate enforcement.</li></ul><p class="pf-note">23,620 ad creatives downloaded; 10,526 relevant ads manually annotated. 2,695 Instagram posts and 329,501 one-star reviews. The data do not establish causal effects on individual users.</p></div>
</section>"""
INDIA_READING_CSS = """<style>
#topbar{display:none!important}
.pf-reading{position:sticky;top:0;z-index:50;background:var(--bg,#fdf0d5);border-block:1px solid var(--rule)}
.pf-reading-inner{max-width:76rem;margin:auto;padding:.5rem 1.25rem;display:flex;align-items:center;gap:.8rem;font:650 .86rem/1.25 var(--f-ui)}
.pf-reading a{color:var(--ink);text-decoration:none;white-space:nowrap}.pf-reading a:hover{text-decoration:underline}.pf-chapters{display:flex;gap:.9rem;overflow-x:auto;min-width:0}.pf-all-projects{flex-shrink:0}.pf-reading button{margin-left:auto;flex-shrink:0;border:1px solid var(--rule);background:#fff;color:var(--ink);padding:.3rem .5rem;border-radius:4px;font:inherit;cursor:pointer}.pf-progress{height:2px;background:var(--rule)}.pf-progress i{display:block;background:var(--red);height:100%;width:0}
.pf-summary{max-width:64rem;width:calc(100% - 2.5rem);margin-inline:auto!important;padding:1rem 1.25rem!important;margin-top:1.3rem!important;margin-bottom:1.3rem!important;background:#fffdf8;border-block:1px solid var(--rule);border-left:3px solid var(--red)}
.pf-summary p,.pf-summary ul{margin:0 0 .5rem}.pf-summary ul{padding-left:1.2rem}.pf-summary li+li{margin-top:.3rem}.pf-summary .pf-note{font-size:.85rem;color:var(--ink-2)}
section[id]{scroll-margin-top:5rem}.pf-paused *{animation-play-state:paused!important}
@media(max-width:640px){.pf-reading-inner{flex-wrap:wrap;gap:.3rem .5rem;padding:.35rem 1rem}.pf-chapters{order:3;width:100%}.pf-summary{width:calc(100% - 2rem);margin-inline:auto!important}section[id]{scroll-margin-top:7rem}}
</style>"""
INDIA_READING_JS = """<script>
(function(){const b=document.getElementById('pf-pause'),bar=document.querySelector('.pf-progress i');if(!b||!bar)return;
const update=()=>{const h=document.documentElement.scrollHeight-innerHeight;bar.style.width=(h>0?Math.min(100,Math.max(0,scrollY/h*100)):0)+'%'};
const stop=matchMedia('(prefers-reduced-motion: reduce)');function setPaused(paused){document.body.classList.toggle('pf-paused',paused);b.setAttribute('aria-pressed',String(paused));b.textContent=paused?'Resume motion':'Pause motion';document.dispatchEvent(new Event('portfolio-motion'))}
setPaused(stop.matches);b.addEventListener('click',()=>setPaused(!document.body.classList.contains('pf-paused')));addEventListener('scroll',update,{passive:true});update();})();
</script>"""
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
.srcc svg{height:auto;width:min(100%,10rem);margin:.6rem auto .8rem}.findings .fi{width:10rem}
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
#pf-top{display:flex;align-items:center;justify-content:space-between;gap:.5rem 1.25rem;flex-wrap:nowrap;max-width:76rem;margin:0 auto;padding:.95rem clamp(1.25rem,4vw,2.5rem);font-family:var(--f-ui);position:relative;z-index:60}
#pf-top .mark{display:inline-flex;align-items:baseline;gap:.55rem;text-decoration:none;color:var(--ink);white-space:nowrap;flex:none}
#pf-top .name{font-weight:800;font-size:1.1rem;letter-spacing:-.01em}
#pf-top .sub{font-size:.84rem;color:var(--ink-3)}
#pf-top nav{display:flex;align-items:center;gap:.4rem 1.15rem;font-size:.87rem;font-weight:600;min-width:0}
#pf-top nav a{display:inline-flex;align-items:center;gap:.32em;color:var(--ink-2);text-decoration:none;white-space:nowrap}
#pf-top nav a:hover{color:var(--ink)}
#pf-top .pf-ic{width:1em;height:1em;flex:none;vertical-align:-.14em}
#pf-top .pf-back{display:none;color:var(--rani);font-weight:700}
#pf-top .pf-dirs,#pf-top .pf-ext{display:flex;align-items:center;gap:.25rem .9rem}
#pf-top .pf-ext a{color:var(--ink)}
@media (max-width:64rem){#pf-top .sub{display:none}}
@media (max-width:54rem){#pf-top .pf-dirs{display:none}#pf-top .pf-back{display:inline-flex}}
@media (max-width:34rem){#pf-top .pf-lbl{display:none}#pf-top nav{gap:.35rem .75rem}#pf-top .pf-ext{gap:.25rem .65rem}}
@media (max-width:23rem){#pf-top{gap:.3rem;padding-inline:.9rem}#pf-top .name{font-size:.95rem}#pf-top .pf-back span{display:none}#pf-top nav{gap:.4rem}#pf-top .pf-ext{gap:.5rem}}
.pf-acts{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1.2rem;max-width:72rem;margin:0 auto;padding:.9rem clamp(1.25rem,4vw,2.5rem) 0;font-family:var(--f-ui)}
.pf-acts .all{font-weight:750;font-size:.75rem;letter-spacing:.12em;text-transform:uppercase;color:var(--rani);text-decoration:none}
.pf-acts .all:hover{text-decoration:underline}
.pf-acts ol{display:flex;flex-wrap:wrap;gap:.4rem;list-style:none;margin:0;padding:0}
.pf-acts li a{display:flex;align-items:center;gap:.5rem;text-decoration:none;padding:.3rem .8rem .3rem .35rem;border:1px solid var(--rule);border-radius:999px;background:var(--card);color:var(--ink);transition:border-color .15s}
.pf-acts li a:hover{border-color:var(--red);color:var(--ink)}
.pf-acts li a[aria-current="page"]{border-color:var(--red);background:#fbe4bd}
.pf-acts .n{display:grid;place-items:center;width:1.6rem;height:1.6rem;border-radius:50%;background:var(--paper-2);font-size:.85rem;font-weight:800}
.pf-acts li a[aria-current="page"] .n{background:var(--red);color:#fff}
.pf-acts .l{display:flex;flex-direction:column;font-weight:650;font-size:.88rem;line-height:1.1}
.pf-acts small{font-weight:400;font-size:.72rem;color:var(--ink-3)}
@media (max-width:40rem){.pf-acts small{display:none}}
.hero.pf-hero{text-align:left;padding-block:clamp(1.5rem,4vw,3rem) clamp(1.5rem,3vw,2.5rem)}
.pf-grid{max-width:72rem;margin:0 auto;display:grid;gap:2rem;align-items:center}
@media (min-width:62rem){.pf-grid{grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr)}}
.pf-kicker{font:700 .8rem/1.2 var(--f-ui);letter-spacing:.1em;text-transform:uppercase;color:var(--rani);margin:0}
.pf-kicker a{color:inherit;text-decoration:none}
.pf-kicker a:hover{text-decoration:underline}
.pf-hero h1{font:800 clamp(2.1rem,4.8vw,3.5rem)/1.05 var(--f-display);letter-spacing:-.025em;margin:.5rem 0 1rem;color:var(--ink)}
.pf-hero .dek{margin:0 0 1rem;max-width:38rem;font-size:clamp(1.1rem,1.6vw,1.25rem);line-height:1.55;color:var(--ink-2)}
.pf-hero .by{font:500 .95rem/1.4 var(--f-ui)}
.pf-stamps,.pf-actions{display:flex;flex-wrap:wrap;align-items:center;gap:.45rem;margin-top:.75rem}
.pf-actions{margin-top:.65rem}
.pf-act-btn{display:inline-flex;align-items:center;gap:.4em;font:700 .84rem/1 var(--f-ui);text-decoration:none;padding:.48em .9em;border:1.5px solid var(--ink);border-radius:999px;background:var(--card);color:var(--ink);transition:background .15s,color .15s}
.pf-act-btn:hover{background:var(--ink);color:var(--paper)}
.pf-act-btn .pf-ic{width:1em;height:1em;flex:none}
.pf-stamp{display:inline-flex;align-items:center;gap:.35em;font:650 .8rem/1 var(--f-ui);color:#780000;background:color-mix(in oklab,#780000 9%,white);border-radius:999px;padding:.42em .75em .36em}
.pf-stamp.award{color:#8a5a00;background:#fff3d1}
.pf-stamp svg{width:1.1em;height:1.1em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.pf-art{margin:0;justify-self:center;width:min(100%,21rem)}
.pf-ink-card{position:relative;isolation:isolate;border:2px solid #1c1b19;border-radius:8px;background:#fffdf8}
.pf-ink-card::before{content:"";position:absolute;inset:-2px;translate:6px 6px;border-radius:inherit;background:repeating-linear-gradient(-45deg,#1c1b19 0 1.1px,transparent 1.1px 4.5px);z-index:-1;pointer-events:none}
.pf-art img{display:block;width:100%;height:auto;border-radius:6px}
.pf-art figcaption{font:500 .85rem/1.4 var(--f-ui);color:var(--ink-3);margin-top:.7rem}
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
    (out / "assets").mkdir(parents=True, exist_ok=True)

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
    html = (
        html[:h0]
        + INDIA_HERO.format(
            title=INDIA_TITLE,
            dek=dek.replace("We read 10,526 of those ads", "Of 23,620 downloaded creatives, we manually annotated 10,526 relevant ads"),
            by=by,
            tally=tally,
            paper_url=INDIA_PAPER_URL,
            github_url=INDIA_GITHUB_URL,
            file_icon=INDIA_FILE_ICON,
            gh_icon=INDIA_GH_ICON,
        )
        + "\n" + INDIA_READING + "\n"
        + html[h1:]
    )

    # English-only kickers; no hand-drawn wobble; the site palette.
    html = re.sub(r'<span class="hi" lang="hi">[^<]*</span>', "", html)
    html = re.sub(r' filter="url\(#(?:wob|wobS|stampInk)\)"', "", html)
    html = re.sub(r"\.attr\('filter', 'url\(#wob\)'\)", "", html)
    for old, new in INDIA_COLOURS.items():
        html = re.sub(re.escape(old) + r"(?![0-9A-Fa-f])", new, html, flags=re.I)
    html = html.replace("rgba(190,50,38,.16)", "rgba(193,18,31,.14)")

    html = refresh_india_sketches(html)

    # Overrides go after the blog's stylesheet so they win; the header and keep-reading block wrap the page.
    css_end = html.index("</style>", html.index("--f-display:")) + len("</style>")
    html = html[:css_end] + _india_fonts(out) + INDIA_CSS + INDIA_READING_CSS + html[css_end:]
    # Move <title> and <meta name="description"> into <head> if the source document placed them after <body>.
    for tag_pat in (r"<title>[^<]*</title>\s*", r'<meta name="description"[^>]*>\s*'):
        m = re.search(tag_pat, html)
        if m and m.start() > html.index("</head>"):
            tag_str = m.group(0).strip()
            html = html[: m.start()] + html[m.end() :]
            head_end = html.index("</head>")
            html = html[:head_end] + tag_str + html[head_end:]
    html = html.replace("%</b><span>of players", "%</b><span> of players")
    body = html.index("<body>") + len("<body>")
    html = html[:body] + INDIA_TOP + html[body:]
    html = _sub(html, "</main>", "</main>\n" + INDIA_END, 1)
    html = _sub(html, '<h2 class="chap">How we did it</h2>', '<h2 class="chap">Methodology</h2>', 1)
    # Omit the exploratory extension: the dedicated EU/UK and US-TV stories now cover it.
    section_start = html.index('<!-- ================= BEYOND ================= -->')
    section_end = html.index('<!-- ================= METHODS ================= -->', section_start)
    html = html[:section_start] + html[section_end:]
    # The old charts queried removed DOM nodes. Drop their initializers too, preserving
    # the closing wrapper of the original chart script.
    charts_start = html.index('/* ---------------- BEYOND ---------------- */')
    charts_end = html.index('\n})();\n</script>', charts_start)
    html = html[:charts_start] + html[charts_end:]
    html = _sub(html, 'function playRound() {\n    const crash', 'function playRound() {\n    if (document.body.classList.contains("pf-paused")) { idle = true; return; } idle = false;\n    const crash', 1)
    html = _sub(html, 'const tick = now => {\n      const t', 'const tick = now => {\n      if (document.body.classList.contains("pf-paused")) { idle = true; return; }\n      const t', 1)
    html = _sub(html, 'if (reduce) return;\n  new IntersectionObserver(es => es.forEach(e => { visible = e.isIntersecting;', 'document.addEventListener("portfolio-motion", () => { if (visible && idle && !document.body.classList.contains("pf-paused")) playRound(); });\n  new IntersectionObserver(es => es.forEach(e => { visible = e.isIntersecting;', 1)
    html = _sub(html, '</body>', INDIA_READING_JS + '</body>', 1)
    guard(html)

    (out / "index.html").write_text(html, encoding="utf-8")
    for sub in ("ads", "cat", "ig", "video"):
        shutil.copytree(blog / "site" / "assets" / sub, out / "assets" / sub, dirs_exist_ok=True)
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
