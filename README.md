# Research portfolio

Aatman Vaidya's research portfolio: four research directions, each told as a data story.

| Page                    | What it covers                                                                                                                                                                                          |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/`                     | Short bio, headline numbers, one tile per direction, publications                                                                                                                                       |
| `/betting/`             | Gambling and betting promotion in three markets, with three acts: India (ads, Instagram, app reviews), Europe and the UK (who Meta delivers gambling ads to), US television (prediction markets on CNN) |
| `/information-seeking/` | How people split questions between Google, YouTube and ChatGPT, from donated histories                                                                                                                  |
| `/ai-safety/`           | Health questions in real chatbot conversations, scored with and without the user's history; earlier Hindi AI-safety benchmark work                                                                      |
| `/tools/`               | Tools built at Tattle Civic Tech: Uli, the Uli dataset, Feluda, the deepfake tipline                                                                                                                    |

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

Text and charts by Aatman Vaidya. Illustrations and screenshots on the tools and AI-safety pages are
Tattle Civic Tech's, CC BY 4.0. CNN frames come from the Internet Archive TV News Archive. Ads shown
are from the Meta Ad Library.
