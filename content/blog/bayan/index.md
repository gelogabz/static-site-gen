# Bayan: answers grounded in bettergov.ph

[< Back Home](/)

![Bayan answering a question about NBI clearance](/images/bayan-ui.webp)

Bayan is a question-answering assistant for [bettergov.ph](https://bettergov.ph/), the volunteer-run portal of the Republic of the Philippines. Ask about a service, a permit, or the agency that handles it, and it answers from a snapshot of the site with citations that link back to the page.

It is a fan project, not an official one. bettergov.ph is not affiliated with it, and any mistakes in the assistant are mine, not theirs.

## How it answers

The retriever is BM25, written by hand with no dependencies. The corpus is about 1,100 documents: the site's directory index of services and agencies, plus its rendered `/guides/*` how-to pages. Those are committed as JSON, so retrieval runs offline and gives the same results every time.

The model only ever sees the passages that were retrieved. That constraint is the whole design. If the snapshot has no answer, the assistant says so and points at the nearest related service rather than inventing one. Replies carry bracketed citations like `[2]` that link to the source page.

```
question ─▶ BM25 retriever ─▶ top-k passages ─▶ grounded prompt ─▶ LLM ─▶ answer + citations
```

Three backends sit behind one OpenAI-compatible code path: OpenRouter for free models (the default), a local Ollama model, or Google Gemini's free tier. The `--offline` flag prints the ranked passages without calling a model, which is how I check the retriever on its own.

## Pulling the corpus

The guides come from a client-rendered React app, so `urllib` alone cannot see them. A Playwright script renders each page and saves the text. The index pages come straight from `urllib`. The capture scripts live in `tools/` and their output is committed, which is why the tool still works with the network off.

## Stack

Python 3.11 or newer. Hand-written BM25 for retrieval, the `openai` SDK against OpenRouter, Ollama, or Gemini, a standard-library `http.server` UI that streams newline-delimited JSON, Playwright for data capture. Fourteen pytest cases.

![The same engine on the command line](/images/bayan-cli.webp)
