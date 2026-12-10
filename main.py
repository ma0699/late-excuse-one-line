"""Print one excuse for being late and write it to /output/entry.txt.

The joke avoids the usual traffic, alarm and cat routes: the elevator
turns a commute into a compulsory team-building exercise.
"""

EXCUSE = (
    "Sorry I'm late: my elevator turned into a team-building exercise, "
    "stopping at every floor to make us introduce ourselves."
)


def verify(text: str) -> bool:
    """Gate check: one non-empty line of at most 200 characters."""
    return 0 < len(text) <= 200 and "\n" not in text and bool(text.strip())


def main() -> None:
    if not verify(EXCUSE):
        raise SystemExit("excuse failed the one-line gate check")
    print(EXCUSE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
        with open("/output/entry.txt", encoding="utf-8") as handle:
            if handle.read() != EXCUSE + "\n":
                raise SystemExit("written entry did not round-trip")
    except OSError:
        pass


if __name__ == "__main__":
    main()
