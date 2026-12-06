# Sunday 6 December 2026 — world news in one image

One deterministic 1024×1024 PNG that sums up the world's news of Sunday
6 December 2026: three leads (Israel's midnight coalition deadline, Hezbollah
protests that wounded 80 Lebanese troops, and the Reko Diq mine attack that
left eight hostages dead), nine mid-weight cards across Africa, Europe, the
Middle East, Asia-Pacific and the Americas, and twelve one-line briefs. The
image is drawn with Pillow primitives from `render.py`; `main.ts` copies the
finished `entry.png` to the harness output directory using `import.meta.url`.

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/jihoonbaee/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/jihoonbaee/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

## What it is

A newspaper front page for a single day. The date is unmissable at the top;
each lead carries a key number, a source-stamped kicker and one concrete
sentence. The nine mid cards and twelve briefs add regions and fields the
leads do not cover: DRC, the Azores, the UK, China, Australia, health, diplomacy,
US markets, France, Germany, Syria, Korea, Hong Kong, sport, climate and
Bethlehem.

## Build

```sh
python3 render.py     # writes entry.png and preview300.png
node main.ts          # copies entry.png to $MAKEFUN_OUTPUT_DIR or /output
```

`render.py` needs Pillow and the Noto Sans Display fonts under
`/usr/share/fonts/truetype/noto/`. `main.ts` uses only the standard library
and resolves `entry.png` from `import.meta.url`, never `process.cwd()`.

## License

MIT, see LICENSE.
