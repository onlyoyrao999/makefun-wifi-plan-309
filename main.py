#!/usr/bin/env python3
"""Wi-Fi outage plan: restart everything, including ourselves."""

import os
import pathlib

LINE = (
    "When the Wi-Fi dies, I restart the router, then myself, "
    "then hold a family meeting to decide who we are without the internet."
)
CAP = 240


def ensure_fits(sentence, cap=CAP):
    """The plan must fit on one line, like a note taped to the router."""
    assert sentence == sentence.strip(), "trim stray whitespace first"
    assert "\n" not in sentence, "one line only"
    assert 0 < len(sentence) <= cap, f"{len(sentence)} chars exceeds {cap}"


def run():
    ensure_fits(LINE)
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    folder.joinpath("entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
