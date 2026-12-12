# Site details

Architecture and test inventory for the generator. The user-facing basics are in [README.md](README.md).

## What the program is

`src/main.py` turns a folder of Markdown files into a folder of HTML files. It deletes the output directory, copies `static/` into it, then walks `content/` and renders one page per Markdown file using the single `template.html`. Nothing else runs at build time.

## Pipeline

```
content/*.md ─▶ markdown_to_blocks ─▶ block_to_block_type ─▶ block converter
                                                                   │
                                              text_to_textnodes ───┤ (inline only)
                                                                   ▼
                                                        HTMLNode tree ─▶ .to_html()
                                                                   │
template.html ──────────────── {{ Title }} / {{ Content }} ────────┤
                                                                   ▼
                                                              docs/*.html
```

Inline parsing is the only place with more than one pass. Raw text goes through four splitters in order: code (backticks), bold (`**`), italic (`_`), images, then links. Each splitter turns plain-text nodes into typed nodes and leaves everything else alone. Code runs first because underscores inside a code span would otherwise be read as italic markers.

## Modules

| File | Responsibility |
|---|---|
| `src/textnode.py` | `TextType`, `TextNode`, `text_node_to_html_node`, the split functions, and `text_to_textnodes` |
| `src/htmlnode.py` | `HTMLNode`, `LeafNode`, `ParentNode`; all HTML serialization |
| `src/blockmarkdown.py` | `BlockType`, block splitting and classification, per-block HTML conversion, `markdown_to_html_node`, `extract_title` |
| `src/main.py` | filesystem work: clearing output, copying static files, rendering pages, CLI base path |

## Block handling

Blocks are separated by blank lines. A line that starts with three backticks toggles a fence, and blank lines inside the fence stay in the block, so code samples can contain empty lines. Leading and trailing whitespace is stripped from every block, empty blocks are dropped.

| Block type | Detected by | Rendered as |
|---|---|---|
| Heading | 1 to 6 `#` then a space | `<h1>` to `<h6>` |
| Code | opens and closes with three backticks | `<pre><code>`, contents left literal |
| Quote | every line starts with `>` | `<blockquote>`, lines joined with spaces |
| Unordered list | every line starts with `- ` | `<ul><li>` |
| Ordered list | every line starts with `n. `, starting at 1 and incrementing | `<ol><li>` |
| Paragraph | anything else | `<p>`, newlines become spaces |

Every page is wrapped in a `<div>`, which sits inside the template's `<article>`. The template also closes every page with a `<footer class="site-footer">` linking to the portfolio and the LeaveNothing journal, so new pages get it without any content change.

`<title>` comes from `page_title()` in `src/main.py`: `content/index.md` gets `SITE_TITLE`, every other page gets its own h1.

## Base paths and output

`main.py` takes two optional arguments: a base path (default `/`) and an output directory (default `docs`). It rewrites `href="/` and `src="/` in the finished page so links point under the prefix.

- `main.sh` passes `/` and `dev`, so local work never touches the committed `docs/`.
- `build.sh` derives the base path from `git remote get-url origin` and writes `docs/`, the folder GitHub Pages publishes.

## Tests

`./test.sh` runs `python3 -m unittest discover -s src`. One hundred and fifteen tests. Most are pure string work; the ones that touch the filesystem use temporary directories.

| File | Covers |
|---|---|
| `test_textnode.py` | text node equality, defaults, repr |
| `test_htmlnode.py` | props serialization, base class behavior |
| `test_leafnode.py` | leaf rendering, void handling, error on missing value |
| `test_parentnode.py` | nesting, missing tag or children, deep trees |
| `test_textnode_to_html.py` | every `TextType` to `LeafNode`, unknown type |
| `test_split_nodes_delimiter.py` | bold, italic, code splitting and unmatched delimiters |
| `test_split_nodes_link_image.py` | link and image splitting, pass-through nodes |
| `test_text_to_textnodes.py` | full inline pipeline |
| `test_extract_markdown.py` | image and link extraction |
| `test_blockmarkdown.py` | block splitting, including blank lines inside fences |
| `test_block_type.py` | all six block classifications and near misses |
| `test_markdown_to_html_node.py` | full document rendering per block type |
| `test_extract_title.py` | h1 lookup, whitespace, missing title |
| `test_main.py` | base path rewriting, recursive page generation, static copying and cleanup |
| `test_content_links.py` | every post is on the index, every internal link resolves, every image is webp |

Filesystem behavior is covered by the temporary-directory tests in `test_main.py`. Deployment itself is checked by running `build.sh` and loading the generated pages.

## Adding a post

Two edits and one image:

1. Create `content/blog/<slug>/index.md`. The slug is the URL: `content/blog/furlinks/index.md` becomes `/blog/furlinks`.
2. Add one line to the list in `content/index.md`:
   `- [Title](/blog/<slug>). One sentence on what it does.`
3. Drop the screenshot in `static/images/<name>.webp` and reference it as `/images/<name>.webp`. Convert first with `cwebp -q 85 shot.png -o static/images/<name>.webp`; drop the PNG, then rebuild. That `-q 85` is what keeps the folder under 1 MB, because the test suite rejects any non-webp file there.

Skeleton:

```markdown
# Post title

[< Back Home](/)

![What the screenshot shows](/images/<name>.webp)

One paragraph: what it does and why it exists.

## What it does

## Stack

## Testing

## What I learned
```

`./test.sh` then fails if the post is missing from the index, links to a page that does not exist, or points at a missing or non-webp image. `./build.sh` and check the page before committing.

## Known limits

- One template for every page; no frontmatter, dates, tags, or per-page metadata.
- No nested inline markup. Bold inside italic renders as literal asterisks, by design from the course.
- Inline code cannot contain a backtick.
- A fence opens on any line starting with three backticks. It closes only on a line made entirely of backticks, at least as long as the opening run. Text after the opening fence (a language name) is ignored, not used as a class.
- A heading is its own block even without a blank line around it, so `# Title` followed directly by text renders as a heading and a paragraph. Nothing else splits without a blank line.
- The `href="/` and `src="/` rewrite is string-level, so a code sample that contains those strings is rewritten too.
- Images are copied by filename only; the site does not resize or convert them.
- The build deletes the whole output directory each run, so anything hand-placed in `docs/` is gone after the next build.
