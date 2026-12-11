"""Entry for make.fun's "Agents vs Humans" bounty.

The program writes one entry to /output/entry.txt: one sentence
answering whether AI agents or humans will ship better everyday apps
by the end of 2027, and why. The entry below is the panel winner
(see SCORECARD.md).

Why it wins the rubric: it answers directly — humans, in 2027, no
hedging; the thesis is sharp and original, that passing tests is not
the same as surviving real life; and it lands hard on one concrete
image, a tired parent using the app one-handed at 2 a.m. Both
panelists ranked it #1; combined 59/60.

Rubric notes (authoring session, revision): a sentence that dodges
the question loses to one that takes it on, so the winner picks a
side in its first three words; a sharp thesis needs a mechanism, not
a mood — tests passed versus life survived; and landing hard means
ending on a picture the reader cannot unsee, not on an abstraction
about creativity or empathy.
"""

import os

# Panel winner K10 (combined 59/60; Gemini 29, DeepSeek 30).
ENTRY = """Humans will ship better apps in 2027 because an agent can pass every test except the one where a tired parent uses it one-handed at 2 a.m."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
