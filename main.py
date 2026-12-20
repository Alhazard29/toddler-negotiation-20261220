import os

LINE = (
    "You sleep first and I'll copy you. No checking if I'm asleep, "
    "because checking means you're awake and I win."
)


def main():
    # Guard the brief's hard limits so an edit can never ship an invalid entry.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} chars, limit is 120"
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
