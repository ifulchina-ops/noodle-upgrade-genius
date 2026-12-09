#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — single best upgrade line."""
import pathlib

LINE = "Stir a spoon of peanut butter into the steaming seasoning broth until it melts silky and roasted-nutty, turning thin soup into a glossy satay sauce that clings to every strand."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line must be 1-180 chars, got {len(text)}"
    assert text.endswith("."), "line must end with a period"
    assert text.count(".") == 1, "line must be exactly one sentence"
    assert text == text.encode("utf-8").decode("utf-8"), "line must be valid UTF-8"
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
