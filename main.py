"""Your Dog's One-Line Yelp Review of Living With You.

Writes one Yelp-style review line, from the dog's point of view,
to /output/entry.txt. Standard library only.
"""


def build_line():
    """Return the review line: rating first, one named household detail."""
    return (
        "4 stars. He named the robot vacuum Kevin, apologises when it "
        "bumps the wall, and still steps over me like furniture. "
        "Would live here again."
    )


def validate_line(line):
    """Check the line against the gate: 1-199 UTF-8 characters, not blank."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(line))
    line.encode("utf-8")
    return line


def main():
    import os

    line = validate_line(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
