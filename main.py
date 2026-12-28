"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "In my defense, that gust flipped me over the curb puddle outside your "
    "9 a.m. meeting, and I chose early retirement rather than arrive "
    "inside-out like a windsock with commitment issues."
)


def main() -> None:
    assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters, over the 200 limit"
    assert ENTRY.count(".") >= 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
