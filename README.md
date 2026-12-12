# static-site-gen

A static site generator written in plain Python. It reads Markdown from `content/`, wraps each page in `template.html`, and writes finished HTML into `docs/`, which GitHub Pages serves at [gelogabz.github.io/static-site-gen](https://gelogabz.github.io/static-site-gen/).

This is one of the projects in the Boot.dev curriculum. The site itself is a collection of write-ups on every Boot.dev project I have finished.

## Run it locally

```sh
./main.sh
```

That builds into `dev/` with a `/` base path and serves it on <http://localhost:8888>. `dev/` is gitignored, so a local look can never overwrite the committed `docs/` build. The server blocks the terminal; stop it with `Ctrl+C`.

## Build for production

```sh
./build.sh
```

Reads the repo name from `git remote get-url origin`, then builds with that name as the base path (`/static-site-gen/` today), which is the subdirectory GitHub Pages uses for project sites. Rename the repo and the next build follows it. Commit the resulting `docs/` folder. Pages publishes it from `main`.

## Tests

```sh
./test.sh
```

Unit-level tests. They cover the Markdown pipeline end to end, from `TextNode` equality up to full document conversion, page generation and static copying against temporary directories, and a check that every internal link in `content/` points at a real page or image.

## Project layout

| Path            | Purpose                                              |
| --------------- | ---------------------------------------------------- |
| `content/`      | Markdown source, one `index.md` per page             |
| `static/`       | CSS and images, copied verbatim into the build       |
| `src/`          | The generator and its tests                          |
| `template.html` | The one page template                                |
| `docs/`         | Generated site (committed for GitHub Pages)          |
| `dev/`          | Local build output (gitignored)                      |
| `build.sh`      | Production build, base path taken from the repo name |
| `main.sh`       | Local build into `dev/` and server                   |
| `test.sh`       | Test runner                                          |

The architecture, data flow, and test inventory are in [SITE-DETAILS.md](SITE-DETAILS.md).
