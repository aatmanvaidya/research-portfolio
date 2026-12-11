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
- **Fonts:** Atkinson Hyperlegible for body text, Noto Sans (variable) for headings, labels and
  numbers, both from `@fontsource`. No web-font CDNs on the Svelte pages.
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
src/lib/components/        SiteHeader, StoryHead, StoryEnd, PaperBox, Stamp, StepFlow, AdGallery,
                           Img + Lightbox, Scrolly, BrandIcon
src/lib/charts/<story>/    one folder of chart components per story (europe, tv, info, health,
                           benchmark, uli, tools); Bars.svelte is shared
src/lib/data/*.json        aggregates the charts read (built by scripts/, committed)
src/routes/                home, betting/{,europe,tv}, information-seeking, health,
                           safety-benchmark, uli-dataset, tools
static/betting/india/      the India story: a static copy of the published blog (see below)
static/media/<story>/      every other image and video the site uses (built by scripts/, committed)
```

### Palettes

The home page is plain white and ink. Each story sets its palette with a theme class on its wrapper;
components read role variables (`--accent`, `--accent-text`, `--accent-soft`, `--hot`, `--cool`,
`--cool-2`, `--good`, `--warm`, `--hl`, `--men`, `--women`), never hex codes.

| Class        | Used by                                            | Source                                     |
| ------------ | -------------------------------------------------- | ------------------------------------------ |
| `.t-betting` | betting overview, Europe                           | Coolors e63946 f1faee a8dadc 457b9d 1d3557 |
| `.t-tv`      | US television                                      | Coolors 00296b 003f88 00509d fdc500 ffd500 |
| `.t-info`    | information seeking                                | Coolors 006d77 83c5be edf6f9 ffddd2 e29578 |
| `.t-health`  | health                                             | Coolors f4f1de e07a5f 3d405b 81b29a f2cc8f |
| `.t-tattle`  | tools, Uli dataset, safety benchmark (Tattle work) | tattle.co.in/theme                         |

Older chart code may still use the first-draft names (`--sindoor`, `--neel`, `--marigold`…); they are
aliases of the role variables in `global.css`.

Shared classes: `.flow` (the page grid, with a `wide` lane), `.prose`, `.section-head` + `.kicker`,
`.lede`, `.fig`/`.fig-title`/`.fig-sub`/`.fig-note`, `.methodology` (the closing methods section,
with `h2` "Methodology" and `h3` per topic), `.caveat`, `.toggle` (buttons with `aria-pressed`),
`.card`, `.btn`, `.ledger` tables, `.ui`, `.num`.

## The India story is a static copy

`static/betting/india/index.html` and its `assets/` are a copy of the published betting-apps blog
(`~/Aatman/code/betting-apps-blog`), rendered by `build_media.py --only india`. The script adds a
strip at the top and a "Keep reading" block at the end that link back into the portfolio, and
refuses to write if it finds an unmasked page name or an Indian phone number. Do not edit the copy
by hand; change the blog or the injected strips in `build_media.py` and rebuild.

It is the one page with exceptions to the rules below: it loads its own Google Fonts and d3 from
cdnjs, keeps the blog's Hindi display lines, and keeps its own look. Link to it as
`link('betting/india/index.html')`: the dev server does not serve the folder URL.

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
