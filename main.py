"""Write the router's one-line excuse to /output/entry.txt."""

import os

EXCUSE = (
    "I dropped your call: your IP lease expired, "
    "and frankly, you were a terrible tenant."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
