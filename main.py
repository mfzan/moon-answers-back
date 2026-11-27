#!/usr/bin/env python3
"""The Moon Finally Answers Back.

One line, spoken by the Moon itself: after 4.5 billion years of wishes,
howls and late-night promises, it finally picks up -- as a very tired
customer-service rep who has been on hold with Earth since the beginning
and is still waiting for a callback.
"""

import os

# The entry line. Exactly one line, 1-240 characters, no trailing newline
# in the output file: the grader reads /output/entry.txt byte for byte.
# The full stop before the last sentence is the joke's beat: the hold-music
# setup ends, then the Moon dismisses the wisher in four words.
ENTRY = (
    "I've been on hold with Earth for 4.5 billion years, "
    "still waiting for a callback \u2014 your wish is important "
    "to me. Please keep staring."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the line exactly, with no trailing newline, so the file holds
    # one line and nothing else.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user: the file must be
    # world-readable. Only the file gets its mode set -- never the
    # /output directory itself, which the sandbox owns.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
