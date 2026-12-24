# Quickstart Check

**Find syntax errors in Python examples before readers copy them.** Run one command to see the file and line to fix. The checker compiles snippets without running them.

**Python 3.10+** · **Standard library only** · [MIT license](LICENSE) · [Contributing](CONTRIBUTING.md)

## Quick start

```sh
git clone https://github.com/vimalsidar/Project-1.git
cd Project-1
python quickstart.py --require-examples README.md
```

You should see `Python examples: 1 | Errors: 0`. The checker just read this example from the page you’re looking at.

```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Vimal"))
```

### See a failure

The [broken example](examples/broken.md#L4) is missing a colon. Try it locally.

```console
$ python quickstart.py examples/broken.md
examples/broken.md:4: expected ':'
Python examples: 1 | Errors: 1
```

Add a colon after `def greet(name)` in the example file and rerun the command. The exit code changes from 1 to 0.

## Check your own documentation

Copy [quickstart.py](quickstart.py) into your project root. By default it reads `README.md`. To check several files, pass their paths.

```sh
python quickstart.py README.md docs/guide.md
```

| What you want | How to write it |
| --- | --- |
| Check a snippet | Label its Markdown fence `python`, `python3` or `py`. |
| Show an incomplete example | Label the fence `python skip`. |
| Display a terminal session | Use `console` or `text`. |
| Catch missing examples | Pass `--require-examples` to fail if there are no complete Python examples across all inputs. |

### GitHub Actions

Add this step after checkout and Python setup in your workflow. See the [workflow configuration](.github/workflows/check.yml) for the complete job.

```yaml
- name: Check README examples
  run: python quickstart.py --require-examples README.md
```

| Exit code | Meaning |
| --- | --- |
| `0` | All checks passed. |
| `1` | A check failed, a Python fence was left open, or required examples were missing. |
| `2` | Invalid arguments or an unreadable input file. |

## Limits

Each snippet must compile independently under the Python interpreter running the command. The checker recognizes top-level backtick and tilde fences with up to three leading spaces. Nested Markdown is outside its scope. It does not verify imports, dependencies, runtime behavior or expected output.

## Development

Run `python -m unittest -v` to test parsing, diagnostics and command-line behavior. See the [contribution guide](CONTRIBUTING.md) for how to reproduce a bug or propose a change.
