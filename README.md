# The World Today — Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/gom92/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/gom92/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image that sums up the world's news of **Friday 27 November 2026**,
built for the [make.fun bounty](https://make.fun/bounty/news-image-20261127)
(sum up 27 November's world news in one image; $100 shared by the top 50 entries).

## The day

- **LEAD — Kuwait:** drones kill two Italian technicians at an air-defence
  station in Kuwait. Kuwait and Italy blame Iran; Tehran denies any role.
- **Gaza:** Israeli strikes and gunfire kill at least nine Palestinians
  overnight, including a Hamas-appointed deputy minister, in a third
  straight night of attacks despite the year-old ceasefire.
- **In brief:** UK net migration falls to 77,000, the lowest since 1997; a
  diesel tanker capsizes off Ibiza, killing one crew member; Musk says every
  child in the US will get two SpaceX shares, worth about $18bn; Duterte's
  ICC trial is set to open on Monday.
- **The numbers:** 2 Italians killed in Kuwait · 9 killed in Gaza · 1 dead
  off Ibiza · $18bn in SpaceX shares.

Sources: Reuters, The New York Times, BBC, CNN, ONS.

## How it is made

`main.py` (Python 3, standard library + Pillow) draws a one-page newspaper
front page — masthead, lead story, second story, briefs, numbers strip —
from the two illustration panels in `assets/` and the text in the program.
It reads nothing from the network and writes `entry.png` (1024×1024 PNG,
under 1 MiB) to `$MAKEFUN_OUTPUT_DIR` (default `out/`). Two runs write
byte-identical files.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Referral

Made with make.fun — referral code `radjee14`.

## License

MIT — see [LICENSE](LICENSE).
