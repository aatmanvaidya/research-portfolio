# AGENTS.md

Notes for anyone (human or agent) working on this repo. The site is Aatman Vaidya's research
portfolio: a home page with four research directions, each opening into a long-form data story.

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
  `bind:clientWidth`. d3 is used only by the ported India story.
- Fonts come from `@fontsource/*` (Rozha One display, Martel body, Khand/Teko UI and numbers,
  Kalam handwriting). No web-font CDNs.

## Paths and imports

- **`#lib` alias** (from `package.json` `imports`, not `$lib`): `import X from '#lib/components/X.svelte'`.
  Imports of `.ts` files **must include the extension**: `#lib/site.ts`, `#lib/paths.ts`.
- **Base path.** Production builds are served from `/research-portfolio` (GitHub Pages project site);
  dev serves from `/`. Override with `BASE_PATH=''` (custom domain) or `BASE_PATH=/other`.
  `paths.relative` is on, so prerendered pages use relative URLs.
- **Never hard-code `/media/...` or `/betting/...`.** Use the helpers in `src/lib/paths.ts`:
  `media('media/tv/x.webp')` for files in `static/`, `link('betting/india/')` for pages.
  Both take paths without a leading slash.

## Layout of the code

```
src/lib/site.ts            people, stories (home tiles), publications: edit text here first
src/lib/styles/global.css  design tokens (paper, ink, sindoor, neel, mehendi, turmeric…) and shared classes
src/lib/components/        StoryHead, StoryEnd, PaperBox, Stamp, Stitch, Scrolly, Img + Lightbox
src/lib/charts/<story>/    one folder of chart components per story; charts/mini/ are the home-tile charts
src/lib/data/*.json        aggregates the charts read (built by scripts/build_data.py, committed)
src/routes/                home, betting/{,india,europe,tv}, information-seeking, ai-safety, tools
static/media/<story>/      every image and video the site uses (built by scripts/build_media.py, committed)
```

Each story sets its accent with a theme class on its wrapper: `.t-betting` (sindoor), `.t-info`
(neel), `.t-health` (mehendi), `.t-tools` (turmeric). Components read `var(--accent)`.

Shared prose classes: `.flow` (the page grid, with a `wide` lane), `.prose`, `.section-head`,
`.lede`, `.fig`/`.fig-title`/`.fig-sub`/`.fig-note`, `.caveat`, `.toggle` (buttons with
`aria-pressed`), `.ledger` tables, `.ui`, `.num`, `.hand`.

## The India story is a port

`src/routes/betting/india/` embeds the published standalone blog. `story.html`, `story.css` and
`story.js` were generated once from the blog's `dist/index.html` and belong together:

- `story.html` is rendered with `{@html}`. Placeholders `%A%` (media folder), `%PAPER%` and
  `%NEXT_ACTS%` are filled in `+page.svelte`.
- `story.css` is scoped under `.india`, with `revert` resets where the site's global classes collide.
  The blog's `chart`/`btn` classes were renamed `b-chart`/`b-btn` for the same reason.
- `story.js` exports `mount()`, called from `onMount`; it returns a cleanup that removes every
  listener, observer and timer, so client-side navigation away and back works.

Edit these by hand with care; do not regenerate them from the blog without re-checking privacy
(below). The data it reads is `src/lib/data/india_*.json`.

## Rebuilding data and media (rarely needed)

Both scripts read folders outside this repo and write committed output, so the site builds without
them.

```bash
cd scripts
uv run python build_data.py                  # all chart JSON: europe, tv, info, health
uv run python build_data.py --only health
uv run python build_media.py --only india europe people
uv run python build_media.py --only tv tools --fetched <folder with cnn_frames/ and tattle/>
```

Sources: `~/Aatman/code/{ad-delivery,tv-news,search-activity,llm-interaction}` and the external drive
`/Volumes/Aatman/research/betting apps`. The CNN frames and Tattle images were fetched once into a
scratch folder; pass it with `--fetched`. Do not download the full Hugging Face datasets
(`aatman/gambling-ads` is over 100 GB, `aatman/us-cable-news` over 1 TB); fetch only the files needed.

## Privacy and accuracy rules

- **Aggregates only** from donated or panel data (search and ChatGPT histories, health chatbot
  conversations). No row-level data, user ids or conversation text leaves `build_data.py`. Example
  requests shown on the site are the paper's own rephrased examples, or are clearly marked as invented.
- **India data comes from the published, masked blog build**: private Facebook page names stay masked
  ("A page named after a person"), phone numbers removed, deepfake ads labelled. Never swap in the
  unmasked source files.
- **English only in the UI.** Translate any Hindi or other Indian-script text and say so
  ("translated from Hindi").
- Unpublished work carries a status stamp (work in progress, in preparation, under review), and every
  number on the page should match its source; when a number changes, change it in the data JSON
  rather than in prose where possible.
- Never read, print or commit `.env` files or tokens from the source projects.

## Deploying

`.github/workflows/deploy.yml` builds with pnpm and publishes `build/` to GitHub Pages on every push
to `main`. In the GitHub repo settings, set Pages → Source to "GitHub Actions". The site will then be
at `https://<user>.github.io/research-portfolio/`.
