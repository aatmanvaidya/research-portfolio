"""Copy and compress every image and video the site uses into static/media/.

Sources live outside this repo (other project folders, the external research drive, files fetched
earlier from Hugging Face and GitHub). The output in static/media/ is committed, so the site builds
without any of them. Re-run only when you want to refresh or add media:

    cd scripts && uv run python build_media.py            # everything
    uv run python build_media.py --only india tv          # some groups

Groups: india, europe, tv, tools, people. Missing sources are reported and skipped.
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


# Hindi ad copy shown as text on the page, with the English the site uses instead (images keep their
# original language; they are the evidence).
INDIA_TRANSLATIONS = {
    "👇अभी अपनी आईडी प्राप्त करने के लिए व्हाट्सएप्प करें👇": "👇 WhatsApp now to get your ID 👇 (translated from Hindi)",
}


def group_india() -> None:
    """Copy the betting-apps blog's published build: media as is, data from the inlined constants.

    The data comes from dist/index.html, not site/assets, because the published build is the one that
    replaces page names of private people and phone numbers ("A page named after a person",
    "[number removed]").
    """
    import re

    dist = CODE / "betting-apps-blog" / "dist"
    for sub in ("ads", "cat", "ig", "video"):
        d = STATIC / "india" / sub
        if d.exists():
            shutil.rmtree(d)
        shutil.copytree(dist / "assets" / sub, d)
    # The story links to its talk slides and chart data; the paper itself is linked from site.ts.
    shutil.copy(dist / "betting_apps_talk.pdf", STATIC / "india" / "betting_apps_talk.pdf")
    if (STATIC / "india" / "data").exists():
        shutil.rmtree(STATIC / "india" / "data")
    shutil.copytree(dist / "data", STATIC / "india" / "data")
    html = (dist / "index.html").read_text()
    DATA.mkdir(parents=True, exist_ok=True)
    for const, name in (("MAN", "india_manifest"), ("IG", "india_ig"), ("DER", "india_derived")):
        m = re.search(rf"const {const} = (\{{.*?\}});\n", html)
        if not m:
            raise SystemExit(f"india: const {const} not found in {dist / 'index.html'}")
        text = m.group(1)
        for hi, en in INDIA_TRANSLATIONS.items():
            text = text.replace(json.dumps(hi)[1:-1], en).replace(hi, en)
        data = json.loads(text)
        (DATA / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    leftovers = re.findall(r"[\u0900-\u097f]+", (DATA / "india_manifest.json").read_text())
    if leftovers:
        print("india: untranslated Hindi left in the manifest:", leftovers[:5])
    print("india: copied the published blog's media and data")


# Broadly targeted ads (all genders, 18-65+) with 30k+ reach, at the two ends of the audience spectrum.
EUROPE_ADS = [
    "1086090937061311", "817940274613918", "1425679269256595", "1365815704901871", "716393014511049",
    "1318141436631391", "1289945896572242", "1619447612435717", "1619772872561586", "738058645670455",
    "2753467845051975", "790976600082318",
]


def group_europe() -> None:
    import duckdb

    roots = [DRIVE / "meta_ads_eu" / "eu_ads_media_download", DRIVE / "meta_ads_uk" / "uk_ads_media_download"]
    want, found = set(EUROPE_ADS), {}
    for r in roots:
        if not r.exists():
            print(f"europe: missing {r}, skipped")
            return
        for d in r.iterdir():
            if not d.is_dir():
                continue
            for f in d.iterdir():
                if f.stem in want and f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
                    found.setdefault(f.stem, f)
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
    print(f"europe: {len(out)} ads")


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
