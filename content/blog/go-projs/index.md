# Learning Go with three tiny modules

[< Back Home](/)

![Two Go programs printing their output](/images/go-projs-terminal.webp)

Three small Go modules from the start of the Go course. None of them do anything useful on their own. Together they cover the parts of Go that trip up someone arriving from Python: modules, imports, local replaces, and pulling in a third-party package.

## mystrings

A package with one function, `Reverse`, that walks a string rune by rune and prepends each one. It is the module the other two import.

```go
func Reverse(s string) string {
	result := ""
	for _, v := range s {
		result = string(v) + result
	}
	return result
}
```

Rune-by-rune matters. Indexing bytes would mangle any non-ASCII text, and Go makes the difference visible in the loop syntax.

## hellogo

A `main` package that prints `mystrings.Reverse("hello world")`, which comes out as `dlrow olleh`. The interesting part is `go.mod`: a `replace` directive points the import path at `../mystrings`, so the module resolves locally instead of from a registry. That is how you develop two modules side by side without publishing either.

## datetest

A one-file program that pulls `github.com/wagslane/go-tinytime` from the module proxy and adds 48 hours to a Unix timestamp. It is the smallest possible test of `go get`, `go mod tidy`, and the import path rules.

```
1585750374 converted to a tinytime is: 2020-04-03T14:12:54Z
```

## Stack

Go 1.27. Three modules, two of them local, one dependency from the proxy. No tests yet; these are exercise programs, and the output in the screenshot is from real runs.
