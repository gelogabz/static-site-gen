# Keyword search before embeddings

[< Back Home](/)

![The search CLI returning five movie titles](/images/rag-terminal.webp)

This one is small: a command-line keyword search over 5,000 movie records, built as the first exercise before the course gets to embeddings and retrieval-augmented generation. It is the "how hard can search be" step, answered honestly.

## What it does

`uv run python cli/keyword_search_cli.py search police` prints the top five matches.

The matching is deliberately naive. Both the query and every title get lowercased, punctuation stripped, and split on whitespace. A movie matches if any query token appears inside any title token, which is why `fast` finds `Faster` and `police` finds the Police Academy sequels. Results keep the dataset order and stop at five.

There is no ranking beyond that, no score, no stemming, no synonyms. A query for `cop` will not find `Police Academy`, and a title that shares a common word with a long query ranks the same as one that shares every word.

## Stack

Python 3.14, no dependencies. `argparse` subcommands put `search` behind a verb, `json` loads the dataset, and `pathlib` resolves the data path relative to the package so the CLI works from any directory.

## What it showed me

Hand-rolled search is a good way to feel the problem that BM25 and vector search solve. Counting token overlap is a dozen lines and gets you something usable for a demo. The moment you want relevance, you need term weights, document frequency, and a story about what to do with words nobody typed exactly.

The README is still empty and there are no tests. Both are on the list for when this grows into the full retrieval project.
