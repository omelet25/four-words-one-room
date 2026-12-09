"""Four Words, One Room entry.

Writes one line (a context sentence plus a blurted spoken reply,
at most 140 characters, no trailing newline) to /output/entry.txt.
The output directory itself is left exactly as it was found.
Standard library only, no network, deterministic.
"""

import os

LINE = (
    "The boss had just told the client I'd finished it. "
    "'Wait \u2014 finished? I haven't even opened it yet.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
