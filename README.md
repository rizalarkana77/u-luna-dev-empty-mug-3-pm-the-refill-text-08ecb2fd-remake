# Empty Mug, 3 PM: The Refill Text

![make.fun badge](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)
![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/rizalarkana77/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd-remake/rank.svg)
![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/rizalarkana77/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd-remake/reward.svg)

Entry for the make.fun competition
[Empty Mug, 3 PM: The Refill Text](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd).

One text from the mug:

> 3pm. you've watered the plant, refilled your coworker, and
> refreshed your inbox twice. i'm the actual cup here. please
> act accordingly. refill?

The mug kept receipts. All day everything else got hydrated --
the plant watered, a coworker refilled, even the inbox
refreshed twice -- while the one actual cup on the desk sits
empty. No generic complaint: a jealous little audit, a deadpan
verdict, and the ask saved for the very last word.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the text --
single line, at most 159 characters, every beat intact -- then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output`). Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
