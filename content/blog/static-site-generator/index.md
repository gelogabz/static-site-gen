# A static site generator in plain Python

[< Back Home](/)

![The generated site on a laptop-sized browser window](/images/static-site-generator-home.webp)

This site is one of the projects in the Boot.dev curriculum, and the one where the code and the thing it renders live in the same repo. The generator reads Markdown from `content/`, folds it through one template, and writes finished HTML into `docs/` for GitHub Pages.

## What it does

- Splits a document into blocks on blank lines, then classifies each block as a heading, paragraph, code fence, quote, or a list.
- Parses inline Markdown into text nodes, then into HTML nodes: bold, italic, inline code, links, and images.
- Walks `content/` recursively, so `content/blog/bookbot/index.md` becomes `docs/blog/bookbot/index.html`.
- Takes a base path argument, which is why the same build works at `localhost:8888` and under `/static-site-gen/` on GitHub Pages.

## How it works

Everything passes through two node types. A `TextNode` holds a piece of inline text plus its kind (plain, bold, italic, code, link, image). An `HTMLNode` is what gets serialized: `LeafNode` for tags with text and nothing inside, `ParentNode` for tags that wrap other nodes. `to_html()` recurses until the whole tree is a string.

Blocks are handled after the inline layer, which sounds backwards but keeps each concern small. A code fence skips inline parsing entirely, since its contents should stay literal. Paragraphs collapse their newlines into spaces before inline parsing, so soft line breaks do not leak into the output.

```python
def markdown_to_html_node(markdown):
    block_nodes = []
    for block in markdown_to_blocks(markdown):
        block_type = block_to_block_type(block)
        # dispatch to the right converter...
    return ParentNode("div", block_nodes)
```

## Testing

The suite runs with `./test.sh` and covers the parser at each layer: `TextNode` equality, delimiter splitting, link and image extraction, block classification, and full document conversion. Most of that is pure string work and finishes in milliseconds; the page-generation and static-copy tests work in temporary directories. It also fails if any internal link in a post points at a page or image that does not exist.

The one gap I know about: any block that starts and ends with three backticks counts as code, even a single line. It has not bitten me yet, and the fix is a line count when I care.

## Build and deploy

`./build.sh` produces the production site with the repo name as the base path. `./main.sh` builds into `dev/` with `/` for local viewing and serves it on port 8888. GitHub Pages publishes the `docs/` folder from `main`, so the generated HTML is committed on purpose in this repo.
