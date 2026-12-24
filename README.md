# Quickstart Check

Catch syntax errors in Python examples before readers copy them. This small command-line tool reports the line in the original Markdown file. It compiles each snippet independently without running it.

## Try it

Use Python 3.10 or newer. No additional packages are needed. Clone the repository and run the checker.

```sh
git clone https://github.com/vimalsidar/Project-1.git
cd Project-1
python quickstart.py --require-examples README.md
```

The command checks this example and reports one example with zero errors.

```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Vimal"))
```

## See a failure

The [broken fixture](examples/broken.md) omits a colon on line 4. Try it without changing any files.

```console
$ python quickstart.py examples/broken.md
examples/broken.md:4: expected ':'
Python examples: 1 | Errors: 1
```

The command intentionally exits with status 1. Adding a colon after `greet(name)` fixes the example.

## Use it in another repository

Copy `quickstart.py` into the project root and add this step after Python setup in your CI workflow.

```yaml
- run: python quickstart.py --require-examples README.md docs/guide.md
```

Replace the paths with files that exist in your repository. Without paths, the tool checks README.md. Exit codes are 0 for success, 1 for failed checks and 2 for input errors.

## Scope

Use backtick or tilde fences tagged `python`, `python3` or `py`. Tag pseudocode as `text` or add `skip` after the language (for example, `python skip`) for intentionally incomplete snippets. The scanner handles top-level fences with up to three leading spaces. It does not parse nested Markdown, run shell commands, check installed dependencies or verify output. Syntax follows the Python interpreter running the tool.

## Contribute

Read the [contribution guide](CONTRIBUTING.md) and run `python -m unittest -v`. For a false positive, include the smallest Markdown sample, the Python version and the expected line number in your issue. Remove credentials and private data first.

A useful next improvement would be support for examples nested in block quotes, with tests for the original line numbers.

## License

[MIT](LICENSE)
