"""Write the one-line excuse to /output/entry.txt.

The line that comes right after "it works on my machine" when it
clearly does not work anywhere else: a specific confession, naming
the exact thing that differed, the exact hour it broke, and the
exact person who watched it die.
"""

import os

LINE = (
    "My laptop still has the .env from March, the staging server "
    "doesn't, and it died at 3 a.m. while Priya from support watched "
    "the demo go blank."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
