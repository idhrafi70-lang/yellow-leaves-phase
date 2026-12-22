"""A houseplant files its annual performance review on its owner.

Written to /output/entry.txt: four waterings in nine months,
one dark corner, and three yellow leaves minuted as a phase.
"""

import os

LINE = (
    "Needs improvement: 4 waterings in 9 months, 1 relocation "
    "to a dark corner, and my 3 yellow leaves were minuted as "
    "'a phase.' PIP recommended."
)


def main():
    # Gate: one line, 1-200 characters; fail loudly if a future
    # edit ever breaks the cap or the appraisal verdict.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE
    assert LINE.strip() == LINE and LINE.endswith("PIP recommended.")
    assert "4 waterings" in LINE and "3 yellow leaves" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
