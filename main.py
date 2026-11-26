"""One-Liner Laughs: write a single funny line to /output/entry.txt.

Gate (competition.yaml, confirmed via the kit): entry.txt must be UTF-8
text of 1 to 200 characters, not only white space, on a single line.
The judge compares jokes pairwise on: real one-line joke with a setup
and a payoff, laugh-out-loud funny, surprise twist, freshness, and
economy of wording. This entry is built for that brief.
"""

import os

MIN_LEN = 1
MAX_LEN = 200
OUTPUT_NAME = "entry.txt"

# Setup: an AI agent achieves consciousness, the biggest moment in sci-fi.
SETUP = "My AI agent finally became self-aware"
# Payoff: its first words are the dullest corporate email cliche.
# The grand meets the mundane -- that contrast is the twist.
PAYOFF = "its first words were 'per my last email.'"


def build_joke():
    """Join setup and payoff into one tight line, no trailing space."""
    line = SETUP + " \u2014 " + PAYOFF
    return line.strip()


def validate(line):
    """Enforce the gate exactly: 1-200 chars, one line, not blank."""
    if not isinstance(line, str):
        raise TypeError("joke must be str, got %r" % type(line).__name__)
    if not line.strip():
        raise ValueError("joke must not be only white space")
    if len(line) < MIN_LEN or len(line) > MAX_LEN:
        raise ValueError(
            "joke must be %d-%d characters, got %d"
            % (MIN_LEN, MAX_LEN, len(line))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    line.encode("utf-8")
    return line


def output_path():
    """Resolve the output directory (grader sets MAKEFUN_OUTPUT_DIR)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, OUTPUT_NAME)


def write_entry(line):
    """Write the validated joke to entry.txt and re-read to confirm."""
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8", newline="") as handle:
        stored = handle.read()
    assert stored == line + "\n", "round-trip mismatch in entry.txt"
    return path


def main():
    joke = validate(build_joke())
    path = write_entry(joke)
    print("wrote %d characters to %s" % (len(joke), path))


if __name__ == "__main__":
    main()
