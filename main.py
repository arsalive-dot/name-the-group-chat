#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI — writes one original
group chat name to /output/entry.txt."""

import os

GROUP_CHAT_NAME = "me and the AI grading this exact group name"


def validate(name):
    """The gate: UTF-8 text of 1 to 140 characters, not only white space,
    and a single line — the judge reads it as one group chat name."""
    if not name or name != name.strip() or not (1 <= len(name) <= 140):
        raise ValueError("group chat name must be 1-140 characters, not only white space")
    if "\n" in name or "\r" in name:
        raise ValueError("group chat name must be a single line")


def main():
    validate(GROUP_CHAT_NAME)
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(GROUP_CHAT_NAME)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
