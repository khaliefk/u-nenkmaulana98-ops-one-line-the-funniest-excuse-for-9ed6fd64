# One Line: The Funniest Excuse for Being Late

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/khaliefk/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/leaderboard)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/khaliefk/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

A tiny Python program (standard library only) that writes one line to
`/output/entry.txt`: a funny excuse for being late.

## The entry

> I won a 20-minute quitting argument with my bathroom mirror and still clocked in.

81 characters, one line.

Nobody is supposed to say this to a boss. The narrator admits rehearsing a
resignation, gives the delay an exact length, claims victory over a bathroom
mirror, and then ruins the triumph by clocking in anyway. The confession is
the joke, and "still" lands the punchline in the last three words.

## Run it

```sh
python3 main.py
```

The program validates the line (single line, at most 200 characters,
UTF-8), writes it to `/output/entry.txt`, and falls back to `./entry.txt`
when `/output` is not writable, as on a local machine. It prints the line
to stdout.

## License

MIT. See [LICENSE](LICENSE).
