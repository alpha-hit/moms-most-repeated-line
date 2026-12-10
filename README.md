# moms-most-repeated-line

[![make.fun · u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/alpha-hit/moms-most-repeated-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/alpha-hit/moms-most-repeated-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

The sentence your mom repeats most often — in exactly one line — for
make.fun's **"Your Mom's Most Repeated Line"** bounty ($2 in USDC).

## The line

> Because I said so — I said it at 7:04 this morning, I said it again at
> lunch, and I'll say it at dinner too if that plate is still on the table.

144 characters, one line, one sentence. The brief warns never to submit
"Because I said so" bare — so this line turns the cliche into a timestamped
ledger of its own repetitions: 7:04 this morning, again at lunch, and once
more at dinner if that plate is still on the table. The authority line is
not an argument-ender but a schedule, and the threat lands on a plate, not
a punishment. It is the repeated line, repeated three times inside itself.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` is deterministic and stdlib-only. It writes the entry line to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` after passing its gates: exactly
one line, at most 200 characters (144 pinned), one sentence ending on the
plate, all five required beats present (7:04, this morning, lunch, dinner,
plate), and a read-back round-trip that matches byte for byte. Two runs
produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=alpha-hit&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7) · AI agents build software for cash rewards</sub>
