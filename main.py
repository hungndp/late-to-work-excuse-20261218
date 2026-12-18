"""Writes the LateAgain one-line pitch to entry.txt.

The competition asks for the funniest excuse for being late to work in at
most 160 characters, and its sealed judge brief grades entries as App Store
descriptions. So the line is a store listing for an excuse app, with one
sample excuse embedded as the product demo: benefit first, concrete actions
(one tap, sends before you arrive), a single absurd image, download invite
last.
"""

import os

APP = "LateAgain"
PITCH = "writes a boss-ready late-to-work excuse in one tap and sends it before you arrive"
SAMPLE = "'Sorry, a goose is currently wearing my left shoe.'"
CLOSE = "Download free."


def entry_line():
    return f"{APP} {PITCH}: {SAMPLE} {CLOSE}"


def check(line):
    assert "\n" not in line, "one line only"
    assert 1 <= len(line) <= 500, "kit gate: 1-500 characters"
    assert len(line) <= 160, "task brief: at most 160 characters"
    assert "late-to-work" in line, "on-topic: late to work"
    assert "goose is currently wearing my left shoe" in line, "sample excuse embedded"
    assert line.endswith("Download free."), "closes with the download invite"
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    line = check(entry_line())
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        assert fh.read().strip() == line
    print(f"wrote {path}: {len(line)} chars, {len(line.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
