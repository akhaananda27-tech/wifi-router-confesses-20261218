# Wi-Fi Router Confesses

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?ref=jfeejy4f)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/akhaananda27-tech/wifi-router-confesses-20261218/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?ref=jfeejy4f)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/akhaananda27-tech/wifi-router-confesses-20261218/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?ref=jfeejy4f)

A one-line, deadpan confession from a Wi-Fi router explaining why it dies at
the worst moment every night — entry for the make.fun bounty
[One Line: Your Wi-Fi Router Finally Confesses](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?ref=jfeejy4f).

The line lives in `entry.txt`. `main.py` reads it and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `./output/entry.txt`),
which is the file the judge reads.

## Run

```sh
python3 main.py
# or, with an explicit output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
