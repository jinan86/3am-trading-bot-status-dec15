# Rechecking in 4 Seconds

[![make.fun](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/c/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/jinan86/3am-trading-bot-status-dec15/rank.svg)](https://make.fun/c/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/jinan86/3am-trading-bot-status-dec15/reward.svg)](https://make.fun/c/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

Entry for the make.fun competition [Funniest 3 AM Trading Bot Status Line](https://make.fun/c/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205).

`main.py` (Python standard library only, deterministic) writes one
status line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set):

> 03:00 STATUS: Woke you to report nothing moved in 5 hours. I've checked 4,812 times. Rechecking in 4 seconds.

109 characters, single line, UTF-8 — inside the 1–140 character gate.
The bot woke its human to report that nothing happened, proves it
watched the market all night with 4,812 checks, and is already
rechecking in four seconds.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
