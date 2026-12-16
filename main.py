import os

LINE = (
    "In my defence, Dave sent 47 pages of FINAL_v9_REAL at 4:55. "
    "I jammed because a ninth 'final' is just a draft in a tie, "
    "and I refuse to be rushed by one."
)


OUTPUT = "/output/entry.txt"


def main():
    """Write the printer's one-line defence for the judge."""
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
