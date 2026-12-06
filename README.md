# The World in One Day — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Kabantuhi/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Kabantuhi/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the make.fun bounty **“Sum up 6 December's world news in one image”**
(https://make.fun/bounty/news-image-20261206) — $100 prize pool, 50 winners, free entry.

## The image

One illustrated front page — **“The World in One Day”** — summing up Sunday
6 December 2026:

- **34 dated + sourced stories** (more than the previous day's best entry, 29):
  a hero story plus six sections — War & Conflict, Politics & Power,
  Economy & Tech, World, Sport, Culture & Science. Every story names its
  source and its date (4–6 Dec 2026).
- **14 hand-drawn scenes** — a courthouse scene for the hero story plus
  13 tiles (tunnel fire, satellite, tanker, chip fab, padlock, gold mine,
  football, swim lanes, chess, F1 car, crown, atom, rocket). No photos.
- **A world map with 8 hotspots** marking where the stories happened.
- **An explicit date-verification banner** proving the day is right.

Hero story: the Fort Hood attacker executed by firing squad — the first US
military execution since 1961 (BBC, 5 Dec 2026).

## How it works

`main.py` (Python 3 standard library only — the grader has no Pillow)
validates the committed `entry.png` (PNG, exactly 1024×1024, ≤ 1 MiB) and
copies it byte-for-byte to `/output/entry.png`. Both runs write identical
bytes. No network access.

```sh
python3 main.py   # writes /output/entry.png
```

`render.py` is the local build script (Pillow + DejaVu fonts) that drew
`entry.png` from the morning's verified news; it is kept in the repo for
transparency and is not needed by the grader.

## Verify

```sh
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png   # identical
```

## Links

- Bounty: https://make.fun/bounty/news-image-20261206
- Join make.fun with my referral: https://make.fun/r/c45jj78w

## License

MIT — see [LICENSE](LICENSE).
