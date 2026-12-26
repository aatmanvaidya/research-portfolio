# AGENTS.md

Notes for anyone (human or agent) working on this repo. The site is Aatman Vaidya's research
portfolio: a minimal home page with three research directions, each project opening into a
long-form data story.

## Toolchain

- **Node via nvm.** Every new shell needs `source ~/.nvm/nvm.sh` first. The version is in `.nvmrc`
  (Node 24); `nvm use` picks it up.
- **pnpm only.** Never use `npm` or `yarn`; there is no `package-lock.json`. The version is pinned in
  `package.json` (`packageManager`).

  ```bash
  pnpm install        # dependencies
  pnpm dev            # http://localhost:5173, served from /
  pnpm check          # svelte-check + TypeScript; keep it at 0 errors, 0 warnings
  pnpm build          # static site in build/, served from /research-portfolio
  pnpm preview        # serve the build at http://localhost:4173/research-portfolio/
  pnpm format         # prettier
  ```

  `pnpm preview` indexes `build/` when it starts. Restart it after a rebuild, or new hashed files 404.

- **Python only through uv**, in the `scripts/` project (Python 3.13). Never `pip install` into the
  system Python. Add a library with `cd scripts && uv add <pkg>`, run with `uv run python …`. Plain
  `python3` with only the standard library is fine for one-off checks.

## Stack

- **SvelteKit 3 + Svelte 5 (runes)**, started from the `sv create` minimal TypeScript template, with
  `@sveltejs/adapter-static`. Config lives in `vite.config.ts` inside `sveltekit({...})`; there is no
  `svelte.config.js`.
- Every page is prerendered (`src/routes/+layout.ts`: `prerender = true`, `trailingSlash = 'always'`).
  `prerender.entries: ['*']` crawls links, and a missing local link fails the build (only `.pdf`
  links are allowed to 404).
- Charts are hand-written SVG or HTML in Svelte components that measure their box with
  `bind:clientWidth`. No chart library. The Europe map's paths are precomputed (see below), so d3 is
  only a build-time dependency of `scripts/build_map.mjs`.
- **Fonts:** Atkinson Hyperlegible for body text everywhere. Headings, labels and numbers use one
  sans-serif per page (table below), from `@fontsource-variable`: each route imports its own
  (`import '@fontsource-variable/ibm-plex-sans/wght.css'`). No web-font CDNs.
- **Icons:** Lucide, imported one icon at a time (`import FileText from '@lucide/svelte/icons/file-text'`).
  Brand marks (GitHub, Google Scholar) are simple-icons paths in `src/lib/brands.ts`, drawn by
  `BrandIcon.svelte`.

## Paths and imports

- **`#lib` alias** (from `package.json` `imports`, not `$lib`): `import X from '#lib/components/X.svelte'`.
  Imports of `.ts` files **must include the extension**: `#lib/site.ts`, `#lib/paths.ts`.
- **Base path.** Production builds are served from `/research-portfolio` (GitHub Pages project site);
  dev serves from `/`. Override with `BASE_PATH=''` (custom domain) or `BASE_PATH=/other`.
  `paths.relative` is on, so prerendered pages use relative URLs.
- **Never hard-code `/media/...` or `/betting/...`.** Use the helpers in `src/lib/paths.ts`:
  `media('media/tv/x.webp')` for files in `static/`, `link('betting/europe/')` for pages. Both take
  paths without a leading slash. `link()` sends paths ending in `.html` (static pages such as
  `betting/india/index.html`) through `media()`.

## Layout of the code

```
src/lib/site.ts            stories, research directions, coverage, publications: edit text here first
src/lib/brands.ts          brand icon paths (GitHub, Google Scholar)
src/lib/styles/global.css  design tokens, per-story palettes and shared classes
src/lib/pen.ts             pen(): a line with pressure, for the drawings
src/lib/components/        SiteHeader, StoryHead, StoryEnd, PaperBox, Stamp, StepFlow, AdGallery, InkDefs,
                           InkPeople, EditorialSketch, InkScenes, Img + Lightbox, Scrolly, BrandIcon
src/lib/charts/<story>/    one folder of chart components per story (europe, tv, info, health,
                           benchmark, uli, tools); Bars.svelte is shared
src/lib/data/*.json        aggregates the charts read (built by scripts/, committed)
src/routes/                home, betting/{,europe,tv}, information-seeking, health,
                           safety-benchmark, uli-dataset, tools
static/betting/india/      the India story: a static copy of the published blog (see below)
static/media/<story>/      every other image and video the site uses (built by scripts/, committed)
```

### Palettes, grounds and heading fonts

The home page is ink on #f4f4f4 (the ground Diagram Chasing uses) with Noto Sans headings. Each
story wraps its content in `<div class="page t-x">`. The theme class sets the role variables
(`--accent`, `--accent-text`, `--accent-soft`, `--hot`, `--cool`, `--cool-2`, `--good`, `--warm`,
`--hl`, `--men`, `--women`); components read these, never hex codes. A `:root:has(.page.t-x)` rule in
`global.css` sets the page ground (`--bg`) and heading font (`--f-head`) for the whole window,
header included. `--paper-2` (bands, empty map cells) is mixed from `--bg`, so it follows the ground.

| Class        | Page                | Palette source                             | Ground  | Headings      |
| ------------ | ------------------- | ------------------------------------------ | ------- | ------------- |
| `.t-betting` | betting overview    | Coolors 2b2d42 8d99ae edf2f4 ef233c d90429 | #edf2f4 | Public Sans   |
| `.t-india`   | India (static page) | Coolors 780000 c1121f fdf0d5 003049 669bbc | #fdf0d5 | Mukta         |
| `.t-europe`  | EU and UK           | Coolors e63946 f1faee a8dadc 457b9d 1d3557 | #f7f3ee | IBM Plex Sans |
| `.t-tv`      | US television       | Coolors 00296b 003f88 00509d fdc500 ffd500 | #f1f5fa | Archivo       |
| `.t-info`    | information seeking | Coolors 006d77 83c5be edf6f9 ffddd2 e29578 | #edf6f9 | Source Sans 3 |
| `.t-health`  | health              | Coolors f4f1de e07a5f 3d405b 81b29a f2cc8f | #f4f1de | Nunito Sans   |
| `.t-uli`     | Uli dataset         | tattle.co.in/theme (plum, pink)            | #fbf1f5 | Work Sans     |
| `.t-bench`   | safety benchmark    | tattle.co.in/theme (indigo, yellow)        | #f3f2f9 | Figtree       |
| `.t-tools`   | tools               | tattle.co.in/theme (coral, cream)          | #fff7ea | DM Sans       |

The Europe ground is a warm paper rather than the palette's own f1faee, which read as green.

The home page wraps its content in `<div class="home">`, which narrows `--site-max` and widens
`--site-gutter` (`global.css`); the site header and every home block read those two variables, so the
header stays aligned with the content.

**Drawings** are pen and ink, after the illustrations in Diagram Chasing's
[Votes in a Name](https://diagramchasing.fun/2024/votes-in-a-name): black line, hatching and stipple
on paper, and one spot colour. Draw ordinary rooms, objects and people as they are (a waiting room,
steel chairs, a ceiling fan, a strip of capsules, phones), not the usual shorthand for India
(paisley, rangoli, elephants, monuments, saffron borders, decorative script).

Reference drawings for the human figures, from the Votes in a Name repo. Open them and look closely
before drawing or changing a person:

- <https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets> (all assets; `output/` has
  a montage of each set, the quickest overview)
- <https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets/crowd> (standing people:
  bodies, clothes, hands, shoes)
- <https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets/face-builder> (head shapes,
  hair, brow-eye-nose lines, beards, glasses)

They are by Reechik Banerjee, under CC BY-SA 4.0 (the repo's code is MIT, its art is not). Ours are
original drawings in that manner: study them, do not trace or embed them. Using one directly would
need the artist's credit on the page and the same licence.

What makes those figures work, and what ours follow:

- **Face:** the brow and the eye are one stroke, an arch that presses into a dot at its right end.
  The far brow runs on down into one long nose line with a small hook. **No mouth**; a moustache or
  beard if anything. Looking down is a lid curving downwards with the pupil under it.
- **Head:** a tall rounded block with an almost straight front edge, the ear at the back at eye
  level, and a gap in the jawline between ear and chin. Hardly any neck: the shoulders start at the
  chin.
- **Hair:** one solid black shape with a hard edge and two or three white flecks. White hair is the
  same shape in outline with a few strands.
- **Line:** a heavy, even contour, with thinner lines inside that taper and often start in mid-air (the
  inside of an arm, a fold, a knee). Clothes are flat: plain, solid black, one pattern or the spot
  colour. Hatching belongs on objects and shadows, not on people.
- **Pose:** give each person their own (typing with both thumbs, poking at a phone held far away),
  with a real lap and knees when seated, and fingers that wrap round what they hold. Screens face
  the person, so we see the back of a phone or a laptop's lid; what they are looking at floats beside
  them on a card.

- `src/lib/components/InkDefs.svelte`, mounted once in the layout, defines the shared effects by id:
  `#ink-line` (roughens every line; `#ink-line-sm` for small tiles), `#ink-hatch`, `-fine`, `-wide`,
  `#ink-cross`, `#ink-stipple`, `#ink-perf`, `#ink-check`. Colours: `--ink-line` (warm black),
  `--ink-paper`, and `--red-oxide`, the spot colour of the home drawing.
- `src/lib/components/InkPeople.svelte` is the face builder every figure on the site uses. It exports
  snippets (`backHair`, `bust`, `plait`, `head`, and `arms` and `fingers` for people at a table or on
  a phone) driven by a `Person` (hair, face, nose, gaze, glasses, beard, grey) and a `Wear` (cut,
  colour, print). Add a hairstyle or a garment there rather than drawing a new head somewhere else.
  `pen()` in `src/lib/pen.ts` turns a centre line into an outline that swells and tapers. The Python
  sketches cannot import it, so `FACE` in `scripts/india_sketches.py` is a pasted copy of one head.
- `src/routes/HomeArt.svelte`, beside the home intro: a waiting room, with three people on steel
  chairs, each on a phone, and what they are looking at above them (a chatbot, a betting ad, a post
  with a slur blacked out), a TV running the news with odds in the ticker, and a red-oxide dado wall.
  The people are in `src/routes/HomePeople.svelte`, their heads from `InkPeople.svelte`.
  A ginger cat sleeps in the bottom-left corner. Four things move: the fan turns, the TV's odds and
  ticker run, the cat's tail tip lifts now and then, and the chatbot card loops a short exchange
  (steps in the component's script). They live in a second SVG stacked over the scene, on
  its own compositing layer, so the ink filter over the still scene is not redrawn every frame. Keep
  new motion there, and stop it under `prefers-reduced-motion`. The ink filter's area is sized from
  shapes without their strokes, so a small group with thick strokes (the tail) needs an empty `rect`
  to widen it, or its edges get clipped.
- `src/lib/components/EditorialSketch.svelte` draws original project-page spot illustrations and scenes;
  `InkScenes.svelte` composes them with HTML captions. The people in the scenes come from
  `InkPeople.svelte`, as do the annotators in `src/lib/charts/uli/Annotators.svelte`. India uses the
  same editorial approach in `scripts/india_sketches.py`, called by the static-story generator.
- `src/routes/Thumb.svelte` draws the home tiles for entries without a picture, with the entry's
  story accent as the spot colour.
- `.ink-card` (`global.css`) is the same look for HTML: a 2px pen line, paper ground and a hatched
  shadow. Every story head's art uses it (the hero mock-ups, and a wrapper around hero images). Set
  `--ink-card-bg` for another ground; it cannot go on an element with `overflow: hidden`.

Home page entries carry their story's theme class. The three research directions are horizontal
collections of project cards. `src/routes/ProjectPreview.svelte` uses real evidence and small data
previews; `Thumb.svelte` remains an ink tile fallback. Keep numerical previews tied to aggregate
data and label illustrative examples. `ResearchSummary.svelte` provides early findings, and `StoryNav.svelte` provides sticky chapter navigation and reading progress. The CDT coverage card has no logo file (the
download was blocked), so `Coverage.logo` is optional and the card falls back to a text wordmark.

**Highlights** in the prose follow Diagram Chasing: `<span class="highlight hot">young men</span>`,
a bold word on a tinted pill (`hot`, `cool`, `cool-2`, `good`, `warm`, `men`, `women`, `ink`, or no
modifier for the accent; add `solid` for white on the full colour). Use them for the few words a
reader should carry away, in the colours the page's charts use for the same thing.

**Text** on the project pages is taken from the papers (in `docs/papers/`) wherever possible: titles
are the paper titles, deks come from the abstracts, and section prose from the paper's own sentences.

Older chart code may still use the first-draft names (`--sindoor`, `--neel`, `--marigold`…); they are
aliases of the role variables in `global.css`.

Shared classes: `.flow` (the page grid, with a `wide` lane), `.prose`, `.section-head` + `.kicker`,
`.lede`, `.fig`/`.fig-title`/`.fig-sub`/`.fig-note`, `.methodology` (the closing methods section,
with `h2` "Methodology" and `h3` per topic), `.caveat`, `.toggle` (buttons with `aria-pressed`),
`.card`, `.btn`, `.ledger` tables, `.ui`, `.num`.

## The India story is a static copy

`static/betting/india/index.html` and its `assets/` are a copy of the published betting-apps blog
(`~/Aatman/code/betting-apps-blog`), rendered by `build_media.py --only india`. The data, text,
charts and flow are the blog's; the look is the portfolio's. The script:

- replaces the blog's lottery-ticket hero with a story head (paper title, dek, byline, ICWSM 2026 and
  Best Paper Runner-Up badges, one ad) and adds the site header, chapter navigation, a short findings summary, and a "Keep reading" block; omits historical EU/UK and US-TV exploration in favor of their dedicated stories;
- drops Google Fonts and copies Mukta and Atkinson Hyperlegible from `node_modules/@fontsource` into
  `assets/fonts/` (run `pnpm install` first);
- maps the blog's colours to the Fiery Ocean palette, removes the hand-drawn wobble filters, tilts
  and offset shadows, and drops the Hindi kicker lines;
- refuses to write if it finds an unmasked page name or an Indian phone number, before and after
  these changes, and stops if a piece of blog markup it rewrites has changed.

Do not edit the copy by hand; change the blog or `group_india()` and the `INDIA_*` strings in
`build_media.py`, and rebuild. The page still loads d3 from cdnjs, and Hindi inside ad text and
quotes stays, with its translations. Link to it as `link('betting/india/index.html')`: the dev
server does not serve the folder URL.

## Rebuilding data and media (rarely needed)

The scripts read folders outside this repo and write committed output, so the site builds without
them.

```bash
cd scripts
uv run python build_data.py                  # all chart JSON: europe, tv, info, health
uv run python build_data.py --only europe
uv run python build_media.py --only india europe people
uv run python build_media.py --only tv tools --fetched <folder with cnn_frames/ and tattle/>
cd .. && node scripts/build_map.mjs          # src/lib/data/europe_map.json from world-atlas
```

- `build_data.py --only europe` also writes the map rules and indicators, the PGSI figures, the
  same-creative examples and the gallery metadata (reach, share of men, age) for the ads shown.
- `build_media.py` resizes images to WebP and cuts the short silent video clips with PyAV (`av`).
- Sources: `~/Aatman/code/{ad-delivery,tv-news,search-activity,llm-interaction,betting-apps-blog}`
  and the external drive `/Volumes/Aatman/research/betting apps` (EU and UK ad media and JSON).
  The CNN frames and Tattle images were fetched once into a scratch folder; pass it with `--fetched`.
- Do not download the full Hugging Face datasets (`aatman/gambling-ads` is over 100 GB,
  `aatman/us-cable-news` over 1 TB); fetch only the files needed.
- Ad Library JSON contains `ad_snapshot_url` values with access tokens. Never print or commit them.

## Privacy and accuracy rules

- **Aggregates only** from donated or panel data (search and ChatGPT histories, health chatbot
  conversations). No row-level data, user ids or conversation text leaves `build_data.py`. Example
  requests shown on the site are the paper's own rephrased examples, or are clearly marked as invented.
- **India data comes from the published, masked blog build**: private Facebook page names stay masked
  ("A page named after a person"), phone numbers removed, deepfake ads labelled. Never swap in the
  unmasked source files. Captions of India ads elsewhere on the site follow the same masking.
- **English only in the UI** (the India copy aside). Translate any Hindi or other non-English ad text
  and say so ("translated from Hindi"); ads in English say "In English in the original".
- Unpublished work carries a status badge (work in progress, in preparation, under review), and every
  number on the page should match its source; when a number changes, change it in the data JSON
  rather than in prose where possible.
- Never read, print or commit `.env` files or tokens from the source projects.

## Deploying

`.github/workflows/deploy.yml` builds with pnpm and publishes `build/` to GitHub Pages on every push
to `main`. In the GitHub repo settings, set Pages → Source to "GitHub Actions". The site will then be
at `https://<user>.github.io/research-portfolio/`.
