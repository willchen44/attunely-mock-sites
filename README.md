# Attunely mock sites

Interactive mock websites for the 「我男友傳這個給我」 reel format: a partner's AI on Attunely sends her a little site, she reacts on camera, and the reel reveals the AI made it. Each site is one self-contained static page (Traditional Chinese, vertical, built to be filmed).

| Site | Plot | Style | Host |
|---|---|---|---|
| `sites/apology-os/` | 對不起 — he apologises after a fight | retro computer desktop | 管家 (knot) |
| `sites/anniversary-arcade/` | 第 365 關 — their anniversary | 8-bit arcade game | 將軍 (spike) |
| `sites/trip-boarding/` | 登機證 — a surprise weekend trip | airline check-in | 國王 (ring) |
| `sites/confession-tarot/` | 命中注定 — asking her to be his girlfriend | midnight tarot | 軍師 (moon) |
| `sites/miss-you-news/` | 號外 — he misses her | breaking-news front page | 偵察官 (sprout) |

The first site of the series (yes-or-yes, the date invitation) lives in the app repo at `ad-studio/date-mock/`.

## Run

```bash
python3 -m http.server 8850
```

Open http://localhost:8850/ and pick a site. Every site takes `?demo=<step>` to jump to a state and `?still` to freeze motion for screenshots.

`shared/` holds the cast art (original colours, never recoloured) and the display font. Font licenses: `shared/FONT-LICENSE.md`. Two sites have a `src/` folder with a `build.py` that regenerates their `index.html`.
