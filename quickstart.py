"""Check the syntax of Python snippets in Markdown without running them."""
import argparse
import re
import sys
from pathlib import Path

OPEN = re.compile(r"^( {0,3})(`{3,}|~{3,})(.*)$")


def check(text):
    """Return the number of examples and a list of (line, message) pairs."""
    fence = None
    count = 0
    errors = []
    for number, line in enumerate(text.splitlines(), 1):
        if fence is None:
            match = OPEN.match(line)
            if not match:
                continue
            spaces, fence, info = match.groups()
            start = number
            if fence.startswith("`") and "`" in info:
                fence = None
                continue
            tags = info.lower().split()
            language = tags[0] if tags else ""
            python = language in {"python", "py", "python3"} and "skip" not in tags[1:]
            snippet = []
        elif re.fullmatch(r" {0,3}" + re.escape(fence[0]) + "{%d,}" % len(fence) + r"[ \t]*", line):
            if python:
                count += 1
                try:
                    compile("\n".join(snippet) + "\n", "<example>", "exec", dont_inherit=True)
                except SyntaxError as exc:
                    errors.append((start + (exc.lineno or 1), exc.msg))
                except (ValueError, OverflowError, RecursionError) as exc:
                    errors.append((start, str(exc)))
            fence = None
        elif python:
            indent = min(len(spaces), len(line) - len(line.lstrip(" ")))
            snippet.append(line[indent:])
    if fence and python:
        errors.append((start, "unclosed Python fence"))
    return count, errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, default=[Path("README.md")])
    parser.add_argument("--require-examples", action="store_true",
                        help="fail if no Python examples are found across the input files")
    args = parser.parse_args(argv)
    total = failures = 0
    for path in args.files:
        try:
            count, errors = check(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            print(f"{path}: {exc}", file=sys.stderr)
            return 2
        total += count
        failures += len(errors)
        for line, message in errors:
            print(f"{path}:{line}: {message}", file=sys.stderr)
    print(f"Python examples: {total} | Errors: {failures}")
    if args.require_examples and not total:
        print("No complete Python examples found", file=sys.stderr)
        return 1
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
