# Research portfolio

Aatman Vaidya's research portfolio: three research directions, each project told as a data story.

| Page                        | What it covers                                                                                      |
| --------------------------- | --------------------------------------------------------------------------------------------------- |
| `/`                         | Research statement, the three directions with their projects, media coverage                        |
| `/betting/`                 | Gambling and betting promotion in three markets: overview of the three acts                         |
| `/betting/india/index.html` | Act one: betting apps in India (ads, Instagram, app reviews), a copy of the published data story    |
| `/betting/europe/`          | Act two: who Meta delivers gambling ads to in the EU and the UK, rules by country, problem gambling |
| `/betting/tv/`              | Act three: prediction-market odds on CNN                                                            |
| `/uli-dataset/`             | The Uli dataset: gendered abuse labelled by activists and researchers in English, Hindi and Tamil   |
| `/health/`                  | Health questions in real chatbot conversations, scored with and without the user's history          |
| `/information-seeking/`     | How people split requests between Google, YouTube and ChatGPT, from donated histories               |
| `/safety-benchmark/`        | Hindi prompts for the MLCommons AI safety benchmark, and what Indian-language evaluation can test   |
| `/tools/`                   | Tools built at Tattle Civic Tech: Uli, Feluda, the deepfake tipline                                 |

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
