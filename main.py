"""Write the one-line entry to /output/entry.txt (UTF-8, single line)."""

import os

ENTRY = (
    "My doctor said, 'Just walk it off,' so I walked 11 miles on a fractured "
    "ankle and now I'm the proud owner of a titanium screw named Kevin."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
