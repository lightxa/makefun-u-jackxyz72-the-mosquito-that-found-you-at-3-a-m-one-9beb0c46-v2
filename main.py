#!/usr/bin/env python3
"""Write one original mosquito line to the entry output file."""

import os

LINE = (
    "3:14 a.m. beside the laundry chair, I bit Gerald, "
    "the mole on your left shoulder; he said hi first."
)


def main() -> None:
    assert len(LINE) <= 100
    assert "\n" not in LINE
    candidates = ["/output/entry.txt", "output/entry.txt"]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            try:
                os.chmod(path, 0o644)
            except OSError:
                pass
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
