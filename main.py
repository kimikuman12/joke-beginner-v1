"""A beginner's joke, self-aware about being new."""

import os

LINE = "Day one of comedy: I told a knock-knock joke, then apologized to the door for disturbing it."


def main() -> None:
    print(LINE)
    try:
        if os.path.isdir("/output"):
            with open("/output/entry.txt", "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
