[![make.fun · u-bussines-alfie-the-microwave-s-best-excuse-d1275488](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/thanhvu261090/makefun-microwave-excuse/rank.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/thanhvu261090/makefun-microwave-excuse/reward.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

# The Microwave's Best Excuse

Entry for the make.fun bounty [The Microwave's Best Excuse](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488): one line, the excuse the microwave gives when it has stopped heating the food but keeps spinning.

## Entry

> I've been spinning for three minutes and your soup is still cold — at this point I'm not a microwave, I'm a lazy Susan with a lightbulb.

## How it works

`main.py` (standard library only) writes the line above to `/output/entry.txt` and checks the kit gate first: UTF-8 text, 1–280 characters, not only whitespace, a single line.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Verification

- `python3 -P -s main.py` run twice; `/output/entry.txt` byte-identical both runs.
- Gate enforced by `gate_check()` in `main.py`: 1–280 characters, single line, not only whitespace, valid UTF-8.
