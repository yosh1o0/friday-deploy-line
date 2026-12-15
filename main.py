"""Writes one line about deploying on a Friday to /output/entry.txt."""

import os

LINE = (
    "Deploying on Friday just gives the bug two days of unsupervised access and a head start."
)


def main() -> None:
    target_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
