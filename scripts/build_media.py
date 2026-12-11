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


# The India act is the published blog (aatmanvaidya.github.io/betting-apps-blog), copied as it is so the
# portfolio holds an exact copy with a way back. Two thin strips are added: one at the top and one at the
# end, linking to the rest of the portfolio with relative URLs.
INDIA_TOP = """<nav id="pf-top" aria-label="Research portfolio"><a href="../../">&larr; Aatman Vaidya &middot; Research portfolio</a><span><a href="../">Betting overview</a><a href="../europe/">Next: Europe and the UK &rarr;</a></span></nav>"""
INDIA_END = """<nav id="pf-end" aria-label="Keep reading"><p>Keep reading in the portfolio</p><a href="../europe/"><b>Europe and the UK</b> The algorithm picks the audience &rarr;</a><a href="../tv/"><b>United States</b> Odds on the news &rarr;</a><a href="../../"><b>All projects</b> Back to the portfolio &rarr;</a></nav>"""
INDIA_CSS = """<style>
#pf-top,#pf-end{font:500 14px/1.4 system-ui,-apple-system,'Segoe UI',sans-serif;color:#15181c;background:#fff}
#pf-top{position:relative;z-index:60;display:flex;flex-wrap:wrap;gap:6px 20px;justify-content:space-between;padding:10px 20px;border-bottom:1px solid #d8dce2}
#pf-top span{display:flex;flex-wrap:wrap;gap:6px 18px}
#pf-top a,#pf-end a{color:#15181c;text-decoration:none}
#pf-top a:hover,#pf-end a:hover{text-decoration:underline}
#pf-end{max-width:1040px;margin:48px auto 0;padding:20px;border-top:1px solid #d8dce2;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
#pf-end p{grid-column:1/-1;margin:0;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#686e78}
#pf-end a{display:block;padding:12px 14px;border:1px solid #d8dce2;border-top:4px solid #e63946;border-radius:8px}
#pf-end b{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#b8202e;margin-bottom:2px}
</style>"""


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
    if "Spurdha" in html or re.search(r"(?<!\d)[6-9]\d{9}(?!\d)", html):
        raise SystemExit("india: unmasked page name or phone number in the render; not copied")
    head_end = html.index("<body>") + len("<body>")
    html = html[:head_end] + INDIA_CSS + INDIA_TOP + html[head_end:]
    html = html.replace("</body></html>", INDIA_END + "</body></html>")
    out = ROOT / "static" / "betting" / "india"
    if out.exists():
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)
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
