"""It Works on My Machine: One Line Excuse — make.fun entry."""

import os

LINE = (
    "It works on my machine — mine still runs my March .env with "
    "FEATURE_FLAG=off, so the 3:07 a.m. crash skipped me and hit "
    "Priya, live on Zoom with the CEO."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert len(LINE) <= 200, f"LINE is {len(LINE)} chars, over the 200 limit"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
