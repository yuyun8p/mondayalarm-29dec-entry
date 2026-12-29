"""Write the one-line Monday-morning excuse entry."""

import os

LINE = (
    "Sorry I'm late — my phone updated overnight, filed my alarm "
    "under 'Later', and Monday accepted the calendar invite "
    "before I was awake to decline it."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
