# Contributing to Quickstart Check

Use Python 3.10 or newer. No installation is required.

## Report a parsing problem

Include the Python version, a minimal Markdown file, your command, and the expected and actual line numbers. Wrap the sample in four backticks so GitHub displays inner fences literally. Remove private data first.

## Propose a change

1. Reproduce the problem with a small test in `test_quickstart.py` for parsing or `test_cli.py` for command-line behavior.
2. Run `python -m unittest -v` and confirm your new test catches the problem.
3. Make the smallest fix, then rerun the tests and `python quickstart.py --require-examples README.md`.
4. In your pull request, describe the behavior change and include the command you tested.

Preserve the original Markdown line numbers. Never execute submitted examples or import packages named in them. Use a temporary directory for tests that create files.
