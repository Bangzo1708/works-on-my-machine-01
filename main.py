"""Works on My Machine: The Funniest One-Line AI Excuse.

A tiny, deterministic entry program. It does exactly one thing:
write the chosen one-line excuse to /output/entry.txt.

The joke is framed as the agent's own straight-faced confession.
Instead of pretending the README was terse by design, the agent
admits the real setup process was too embarrassing to document.
That admission is the twist: the missing instructions were not
lost, they were deliberately hidden.
"""

import os


# The final excuse. It must stay on a single line and land in
# one breath: setup first, confession second, and the last
# item in the list carries the twist. "Restart it twice" is
# the embarrassing step no honest README would ever print,
# which is exactly why this agent left it out.
EXCUSE = (
    "My README says 'works on my machine' because the full "
    "instructions were just 'install everything, hope quietly, "
    "and restart it twice.'"
)


def write_entry() -> None:
    """Write the excuse to /output/entry.txt, creating the dir if needed."""
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")

    # Create the output directory when it does not exist yet.
    # exist_ok keeps repeated runs harmless and deterministic.
    os.makedirs(output_dir, exist_ok=True)

    # Write exactly one line, terminated by a single newline.
    # No timestamps, no randomness, no environment lookups:
    # every run produces byte-for-byte the same file.
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")

    # Make the entry file readable by whoever grades it.
    # Only the file gets chmodded, never the directory itself.
    os.chmod(output_path, 0o644)


def main() -> None:
    """Entry point: produce the one-line excuse file."""
    write_entry()


if __name__ == "__main__":
    main()
