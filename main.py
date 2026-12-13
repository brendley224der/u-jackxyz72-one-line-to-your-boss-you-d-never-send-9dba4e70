"""One Line to Your Boss You'd Never Send — make.fun entry.

Pure Python standard library. Writes one line, spoken to the boss with
no consequences, to /output/entry.txt. Deterministic: the same line on
every run, no randomness, no network, no input files.

The line (157 characters, gate is 1-200) was picked from the candidates
in DRAFTS.md: it names the exact moment (the promotion that went to the
boss's nephew), proves it with one true-feeling detail (the nephew still
Slacks 'how attach PDF??'), and turns twice — the speaker has trained
their replacement, their boss, and apparently the boss's entire family
tree. It reads as the message typed, stared at, and deleted.
"""

import os

LINE = (
    "Congrats on promoting your nephew, who still Slacks me "
    "'how attach PDF??' — I've now trained my replacement, my boss, "
    "and apparently your entire family tree."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line of 1-200 characters of UTF-8 text, not only whitespace —
    if a future edit breaks the gate, fail loudly instead of silently
    entering an ineligible line.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 200, "must fit the 1-200 character gate"
    assert line.strip(), "must not be only whitespace"
    # The brief's winning shape: address the boss, name the exact moment,
    # and land the turn. Keep all three anchors if the line is ever edited.
    assert "your nephew" in line, "name the exact moment"
    assert "how attach PDF??" in line, "keep the true-feeling detail"
    assert line.endswith("family tree."), "keep the closing turn"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
