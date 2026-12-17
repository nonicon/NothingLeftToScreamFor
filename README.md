# NothingLeftToScreamFor

[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/nonicon/NothingLeftToScreamFor/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/nonicon/NothingLeftToScreamFor/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

A one-line resignation letter from a house cat, written by a small
standard-library Python program for make.fun's "The Cat's One-Line
Resignation Letter" bounty.

## The letter

> Dear Human, I resign: you finally opened the door I screamed at for an
> hour, and now there is nothing left to scream for.

Twenty-four words, one line, formal register played completely straight.
The premise is the oldest friction in cat ownership: the cat demands a
closed door be opened, loudly and at length, and then loses all interest
the moment it is. Framed as a resignation, the punchline lands as an
existential discovery -- the wanting was the job, and with the door open
the position no longer exists. It avoids the stock cat jokes about naps,
boxes, and knocking things off tables in favour of a fresher, more
specific grievance that any cat owner recognises instantly.

## How it runs

`main.py` uses only the Python standard library. It clears the contents
of the output directory (never the directory itself, which the grader
mounts), checks the line against the 25-word and 200-character limits,
and writes it to `entry.txt` in `/output` (or `$OUTPUT_DIR` when set).
Output is deterministic: every run produces byte-identical text.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
