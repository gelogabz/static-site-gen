# Sloperator: an interpreter for SlopLang

[< Back Home](/)

![FizzBuzz running in Sloperator](/images/sloperator-terminal.webp)

Sloperator is a tree-walking interpreter for SlopLang, a small language built on Boot.dev's AI coding starter repo. The joke is the vocabulary: `slop` declares a variable, `clanker` defines a function, `hallucinate` prints, and every statement ends with a sparkle. The work underneath is a normal three-stage interpreter.

## The pipeline

The lexer turns source text into tokens. The parser turns tokens into an AST. The evaluator walks the AST with a scope chain and produces values. `runner.py` wires the three stages together, and `sloperator.py` is the CLI in front of it.

SlopLang has integers, floats, booleans, strings, and functions with closures. Control flow is `vibe`/`nah` for if/else and `ralph` for while loops. Strings must use curly quotes; a straight quote is a lexical error on purpose, because it forces the lexer to actually think about Unicode.

```slop
clanker describe(count) {
    vibe count > 1 {
        ship “big slop”✨
    } nah {
        ship “small slop”✨
    }
}
```

`--check` runs the lexer and parser without executing anything. On success it prints nothing and exits 0; lexical and syntax errors go to stderr with status 1. Runtime errors cannot show up there because nothing runs.

## Tooling

The language spec lives in `docs/spec.md` and covers keywords, values, scoping, control flow, operators, grammar, and the error format. Tests are pytest, with 181 cases passing at the moment. Ruff handles formatting and linting, `ty` handles type checking, and uv manages the environment.

There is also a playground: `uv run playground/server.py` serves an editor on port 8080, which is the fastest way to try a snippet without touching a file.

## What I took from it

The lexer was the easy part. The parser taught me lookahead and error recovery. The evaluator taught me the difference between an environment and a scope, and why closures need the one they were born in. Writing 181 tests felt excessive until the first refactor.
