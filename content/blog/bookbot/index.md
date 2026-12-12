# bookbot, rebuilt

[< Back Home](/)

![A reading report for Pride and Prejudice](/images/bookbot-report.webp)

bookbot was my first Boot.dev project. The original counted words in a text file and printed a few letters. I went back and rebuilt it into a tool I would actually reach for when I want to know what a book looks like from a distance.

## What it does

Point it at any text file and it prints four things: total word count, how often each letter shows up (with its share of all letters and a bar scaled to the biggest one), and the most common words with counts. The `--top N` flag controls how many rows appear.

Two details I care about. Apostrophes stay inside words, so `don't` is one word and not two. And output is plain text with no color codes, which means it pipes into `less`, `grep`, or a file without cleanup.

Failure is boring on purpose. A missing file, an empty file, or a path that is a directory prints one line and exits non-zero. No traceback.

## Sample output

```
----------------------------------------------------------------
  BOOKBOT  ·  a reading report
----------------------------------------------------------------
  file     books/pride-and-prejudice.txt
  words    127,378
  letters  564,000

  LETTER FREQUENCY
    e  ████████████████████████████     72,593   12.9%
    t  ███████████████████              49,343    8.7%
    a  █████████████████                43,826    7.8%

  MOST COMMON WORDS
    the            ████████████████████████████      4,665
    to             ██████████████████████████        4,325
----------------------------------------------------------------
```

## Stack

Python 3.13, standard library only. `argparse` for the CLI, `collections.Counter` for the counting, `re` for tokenizing words, `pathlib` for paths. No dependencies to install.

## Testing

Eight `unittest` cases. The counting lives in `stats.py` as pure functions, text in and plain data out, so the tests need no fixtures and no temporary files. The screenshot above was rendered from a real run on the full novel, not hand-typed.
