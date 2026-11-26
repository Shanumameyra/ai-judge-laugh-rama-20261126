"""Make the AI Judge Laugh — entry program.

Writes a single original one-line joke about office life to
/output/entry.txt. Deterministic: no network, no randomness, no
clock, no environment dependence beyond the output path override
used for local verification (OUTPUT_PATH).
"""

import os

# The joke line. One line, under 200 characters, about office life.
JOKE = "At our team-building day the trust fall failed \u2014 nobody caught me, and HR called it a valuable lesson in self-reliance."


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    text = JOKE.strip()
    assert 1 <= len(text) <= 200, "joke must be 1-200 characters"
    assert "\n" not in text, "joke must be a single line"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
