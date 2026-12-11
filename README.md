# Research portfolio

Aatman Vaidya's research portfolio: three research directions, each project told as a data story.

| Page                        | Paper or project                                                        |
| --------------------------- | ----------------------------------------------------------------------- |
| `/`                         | Research statement, the three directions, coverage and publications     |
| `/betting/`                 | Gambling Ads in India, Europe and on US Television (overview)           |
| `/betting/india/index.html` | Quantifying the Illicit Ecosystem of Betting Apps in India (ICWSM 2026) |
| `/betting/europe/`          | Auditing Gambling Ads on Meta in the EU and the UK                      |
| `/betting/tv/`              | Prediction Markets on US Cable News                                     |
| `/uli-dataset/`             | The Uli Dataset: An Exercise in Experience Led Annotation of oGBV       |
| `/health/`                  | Women’s Health in AI Conversations                                      |
| `/information-seeking/`     | Information Seeking Across ChatGPT, Google Search and YouTube           |
| `/safety-benchmark/`        | AI Safety Benchmark Datasets in Hindi, and Indic language capabilities  |
| `/tools/`                   | Tools to Respond to Online Harms (Uli, Feluda, the deepfake tipline)    |

## Run it

```bash
source ~/.nvm/nvm.sh && nvm use
pnpm install
pnpm dev
```

Open http://localhost:5173. `pnpm build` writes the static site to `build/` for
`/research-portfolio`; `pnpm preview` serves it.

See [AGENTS.md](AGENTS.md) for how the code is organised, how data and media are rebuilt, and the
privacy rules the site follows.

## Credits

Text and charts by Aatman Vaidya. Illustrations and screenshots on the Tattle pages (tools, Uli
dataset, safety benchmark) are Tattle Civic Tech's, CC BY 4.0. CNN frames come from the Internet
Archive TV News Archive. Ads shown are from the Meta Ad Library. Icons from Lucide; brand marks from
Simple Icons.
