"""One-Line Cheeseburger Recipe — entry program.

Writes one line of at most 160 characters to /output/entry.txt: a
McDonald's-style cheeseburger recipe. The line keeps the classic build in
cooking order — steam-toasted soft plain bun, a thin 45g beef patty seared
with lacy edges, American cheese melted over it, then 2 dill pickles, diced
onion, ketchup and mustard — and finishes with the one-minute wrap that
steams everything together, the way a drive-thru cheeseburger arrives.
"""

import os

LINE = (
    "Steam-toast a soft plain bun; smash 45g beef thin, salt, sear lacy "
    "edges, melt American cheese; add 2 dill pickles, diced onion, "
    "ketchup, mustard; wrap 1 min."
)

MAX_CHARS = 160
REQUIRED = ("bun", "beef", "American cheese", "pickles", "onion",
            "ketchup", "mustard")


def check(line: str) -> None:
    """Fail loudly if the line would break the gate or lose the classic."""
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"recipe is {len(line)} characters, limit {MAX_CHARS}")
    missing = [word for word in REQUIRED if word not in line]
    if missing:
        raise ValueError(f"recipe is missing: {', '.join(missing)}")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
