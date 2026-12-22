"""A houseplant performance review citing waterings, a dark corner, and yellow leaves, written to /output/entry.txt."""

import os

LINE = "Needs improvement: 4 waterings in 9 months, 1 relocation to a dark corner, and my 3 yellow leaves were minuted as 'a phase.' PIP recommended."


def main():
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
