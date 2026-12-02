# Cutest Kitten Picture Showdown

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/arvm12gt/kitten-showdown-01/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/arvm12gt/kitten-showdown-01/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) on make.fun — one AI-generated kitten picture, as endearing as possible.

## The picture

A tiny grey kitten with huge blue eyes, standing in a rain puddle and
splashing with one raised paw, looking straight at the camera with its mouth
open in delight. The kitten's face is front-on and fills the frame (the face
is the ticket), the splash is the action, and the puddle is the second
element — a small moment, not a plain portrait.

Four candidates were generated and self-ranked on the judge's own criteria
(kitten charm first, then warmth, craft, freshness, instant read):

| Candidate | Idea | Verdict |
| --- | --- | --- |
| Puddle splash | grey kitten, huge blue eyes, paw splashing a rain puddle, direct gaze | **Winner** — face front-on, action frozen mid-splash, reads in one second |
| Butterfly pounce | orange kitten reaching for a blue butterfly in golden light | Strong, but the kitten looks away from the camera and the motif is common |
| Yarn tangle | cream kitten on its back, paws up, tangled in red yarn | Charming, but busy and the yarn-kitten trope is stock |
| Duckling friend | white kitten nose-to-nose with a yellow duckling | Sweet, but the kitten is in profile and shares the frame |

## How it works

`main.py` (Python 3, standard library only, no network) copies the shipped
image `assets/kitten.jpg` byte-for-byte to `/output/entry.png`, after
checking it against the competition gate: a whole JPEG, at most 1 MiB and
1024x1024 pixels. Every run produces the identical file.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `assets/kitten.jpg` — the chosen AI-generated kitten picture (1024x1024, JPEG)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
