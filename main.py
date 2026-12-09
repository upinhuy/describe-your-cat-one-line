"""Write the one-line cat description to /output/entry.txt."""

import os

LINE = (
    "Mochi, a one-eared calico with a moustache only on her left side, "
    "screams at my bedroom door at 4:12 a.m., floods the sink she sleeps in, "
    "and pays rent in one dead gecko a week."
)


def main() -> None:
    # Gate: one UTF-8 line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE and LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
