"""One-line language roast entry for make.fun.

Writes a single-line roast of JavaScript, aimed at the
language itself rather than the people who write it.
The joke rests on JavaScript's famously loose equality quirks.
Output goes to /output/entry.txt with no trailing newline.
"""

import os

ENTRY = "JavaScript agrees with everyone: [] == '' is true, '' == 0 is true, [] == 0 is true — a language so flexible it has never meant a single thing it said."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
