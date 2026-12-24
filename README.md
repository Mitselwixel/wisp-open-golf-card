# Draw Your Wisp Open Golf Card

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/Mitselwixel/wisp-open-golf-card/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/Mitselwixel/wisp-open-golf-card/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

Entry for the make.fun bounty
[Draw Your Wisp Open Golf Card](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7).

A 1024×1024 golf card for golfer **lur** at The Wisp Open, the code-golf
contest where every byte of a program is a stroke. A glowing wisp arcs
like a tee shot over a midnight fairway to the flag, above a cream paper
scorecard listing all ten holes with their published par in bytes —
170, 234, 227, 250, 406, 238, 511, 315, 596, 593 — for a total par of
3,540 bytes.

## Run

```sh
python3 main.py        # writes /output/entry.png (stdlib only)
python3 draw_card.py   # redraws entry.png from scratch (needs Pillow)
```

`main.py` copies the committed `entry.png` byte for byte, so repeated
runs are identical. `draw_card.py` is the deterministic drawing script
that produced the card.

## License

MIT — see [LICENSE](LICENSE).
