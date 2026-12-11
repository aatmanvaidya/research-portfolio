"""Original decorative pen-and-ink vignettes for the static India story.

Keep all captions and statistics in the blog HTML. The drawings depict generic
objects, not actual advertisements, users or recordings.
"""
from __future__ import annotations

import re

INK = "#1c1b19"
PAPER = "#fffdf8"
SPOT = "#c1121f"


def phone(content: str, x: int, y: int, angle: int = 0) -> str:
    """A slightly tilted telephone, with a generic ad, feed, review or video."""
    inside = {
        "ad": '<path d="M7 24 H43 V58 H7Z" fill="SPOT"/><path d="M8 54 L18 43 26 47 40 29" fill="none" stroke="PAPER" stroke-width="2"/><path d="M31 31 L40 29 38 38" fill="none" stroke="PAPER" stroke-width="2"/>',
        "feed": '<path d="M7 24 H24 V39 H7Z M26 41 H43 V56 H26Z" fill="SPOT"/><path d="M26 24 H43 V39 H26Z M7 41 H24 V56 H7Z" fill="url(#HATCH)"/><path d="M11 34 l5 -6 4 6 M28 51 l4 -6 7 7" stroke="PAPER" fill="none"/>',
        "review": '<path d="M12 28 l2 4 4 .6 -3 3 .7 4 -3.7 -2 -3.7 2 .7 -4 -3 -3 4 -.6Z" fill="SPOT" stroke="none"/><path d="M21 34 H40 M9 44 H40 M9 50 H33 M9 56 H37" fill="none" stroke-width="1.25"/>',
        "video": '<path d="M7 24 H43 V58 H7Z" fill="url(#HATCH)"/><circle cx="25" cy="37" r="9" fill="PAPER"/><path d="M20 35 Q15 26 25 27 Q33 26 34 35 Q26 29 20 35Z" fill="INK"/><path d="M11 58 Q12 47 25 47 Q38 47 39 58Z" fill="SPOT"/><path d="M23 37 h1 M29 37 h1 M25 38 l1 3 M23 43 q3 2 5 0" fill="none" stroke-width="1"/>',
        "chat": '<path d="M17 24 H42 V38 H20 l-3 3Z" fill="SPOT"/><path d="M22 29 h15 M22 34 h10" stroke="PAPER"/><path d="M8 43 H34 V54 H11 l-3 3Z" fill="PAPER"/><path d="M12 47 h17 M12 51 h12" stroke-width="1"/>',
    }[content]
    return f'''<g transform="translate({x} {y}) rotate({angle} 25 46)">
      <path d="M6 2 Q1 3 1 10 V85 Q1 92 8 92 H42 Q50 92 50 85 V9 Q50 2 43 2Z" fill="INK"/>
      <path d="M8 1 Q3 1 3 7 V83 Q3 89 9 89 H43 Q49 88 49 82 V8 Q49 1 43 1Z" fill="PAPER"/>
      <rect x="7" y="10" width="38" height="70" rx="2" fill="PAPER"/>
      <path d="M18 6 H32 M20 85 H31" fill="none"/><circle cx="13" cy="16" r="3" fill="INK"/>
      <path d="M19 15 H40 M19 19 H29" fill="none" stroke-width="1"/>
      {inside}
      <path d="M11 64 H39 M11 69 H30 M11 74 H36" fill="none" stroke-width="1.1"/>
      <path d="M5 13 V78" stroke="PAPER" stroke-width=".7"/>
    </g>'''


def slip(x: int, y: int, angle: int = 0) -> str:
    return f'''<g transform="translate({x} {y}) rotate({angle})">
      <path d="M4 3 H54 L58 72 H5Z" fill="INK"/>
      <path d="M1 0 H52 L55 68 L5 71Z" fill="PAPER"/>
      <path d="M9 9 H44 M9 15 H33" stroke="SPOT" stroke-width="2.5"/>
      <path d="M11 25 H43 M11 33 H37 M12 42 H45 M12 50 H38 M12 59 H45" stroke-width="1.2"/>
      <path d="M5 66 H54 V70 L5 71Z" fill="url(#HATCH)" stroke="none"/>
    </g>'''


def arrow(d: str) -> str:
    return f'<path d="{d}" stroke="SPOT" stroke-width="2.2" fill="none"/>'


def sketch(kind: str, cls: str = "") -> str:
    h = f"india-hatch-{kind}"
    f = f"india-ink-{kind}"
    ground = '<path d="M10 111 Q74 97 169 113 L146 125 L21 122Z" fill="INK" stroke="none"/><path d="M10 111 Q74 97 169 113 L146 125 L21 122Z" fill="url(#HATCH)" stroke="none" opacity=".6"/>'
    if kind == "paid":
        drawing = ground + phone("ad", 64, 15, -11) + slip(111, 46, 12) + arrow("M124 39 Q106 16 91 19 M99 14 L91 19 98 26")
    elif kind == "organic":
        drawing = ground + phone("feed", 26, 17, -11) + phone("feed", 102, 17, 11) + arrow("M70 48 Q90 28 109 48 M99 43 L109 48 101 52")
    elif kind == "reviews":
        drawing = ground + phone("review", 48, 10, -7) + slip(103, 37, 12) + '<path d="M113 52 l24 -3 M113 58 l17 -2" stroke="SPOT" stroke-width="3"/>'
    elif kind == "mismatch":
        drawing = ground + phone("ad", 20, 14, -9) + phone("review", 108, 14, 9) + '<path d="M80 55 H100 M80 65 H100 M83 72 L98 48" stroke="SPOT" stroke-width="2.8"/>'
    elif kind == "removed":
        drawing = ground + phone("ad", 25, 12, -9) + '''<g transform="translate(120 63)">
          <path d="M-3 -35 H6 V-29 H-3Z" fill="INK"/><circle r="29" fill="PAPER" stroke-width="2.3"/><circle r="24" fill="url(#HATCH)" stroke-width=".8"/>
          <circle r="20" fill="PAPER" stroke="none"/><path d="M0 -19 V-15 M19 0 H15 M0 19 V15 M-19 0 H-15 M0 0 V-14 M0 0 L12 8" fill="none" stroke-width="2"/>
          <circle r="2" fill="INK"/></g><path d="M24 37 L77 75 M27 76 L72 37" stroke="SPOT" stroke-width="3.5"/>'''
    elif kind == "synthetic":
        drawing = ground + phone("video", 23, 21, -12) + phone("video", 62, 11, 0) + phone("video", 101, 21, 12) + '<path d="M140 12 l3 8 8 3 -8 3 -3 8 -3 -8 -8 -3 8 -3Z" fill="SPOT"/>'
    elif kind == "redirect":
        drawing = ground + phone("ad", 15, 15, -8) + phone("chat", 114, 15, 8) + arrow("M64 47 Q88 30 119 46 M109 39 L119 46 110 50 M64 72 Q92 88 117 69 M108 68 L117 69 114 78") + '<path d="M79 51 h19 v18 H79Z" fill="PAPER"/><path d="M83 56 l10 10 M93 56 L83 66" stroke="SPOT" stroke-width="2"/>'
    else:
        raise ValueError(kind)
    svg = f'''<svg class="{cls}" viewBox="0 0 180 132" aria-hidden="true" focusable="false">
      <defs><filter id="{f}" x="-8%" y="-8%" width="116%" height="116%"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.2" xChannelSelector="R" yChannelSelector="G"/></filter>
      <pattern id="{h}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(-40)"><path d="M1 0 V5" stroke="INK" stroke-width="1"/></pattern></defs>
      <g stroke="INK" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round" filter="url(#{f})">{drawing}</g></svg>'''
    return svg.replace("HATCH", h).replace("INK", INK).replace("PAPER", PAPER).replace("SPOT", SPOT)


def refresh_india_sketches(html: str) -> str:
    """Replace only decorative SVGs in the two known published-blog sections."""
    replacements = [
        (r'<svg viewBox="0 0 140 70" aria-hidden="true">.*?</svg>', ("paid", "organic", "reviews"), ""),
        (r'<svg class="fi" viewBox="0 0 160 100" aria-hidden="true">.*?</svg>', ("mismatch", "removed", "synthetic", "redirect"), "fi"),
    ]
    for pattern, kinds, cls in replacements:
        count = len(re.findall(pattern, html, flags=re.S))
        if count != len(kinds):
            raise RuntimeError(f"India decorative SVGs changed: wanted {len(kinds)}, found {count}")
        sequence = iter(kinds)
        html = re.sub(pattern, lambda _: sketch(next(sequence), cls), html, flags=re.S)
    return html
