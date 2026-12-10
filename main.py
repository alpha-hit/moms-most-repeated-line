"""Your Mom's Most Repeated Line — make.fun entry.

The brief: ONE line, at most 200 characters — the sentence your mom repeats
most often. One line only, no paragraphs, no lists. It has to carry the whole
mom: the warning, the question, the catchphrase heard at every age. Judged two
at a time on authenticity, specificity and humour. "A line only your mom could
say beats a line any mom could say. One exact detail will always beat a
generic line about moms being caring."

WIN METHOD — three ORIGINAL candidate lines drafted in-session, sharpest one
submitted:

A (REJECTED) — the jacket line:
    "Put your jacket on — I checked, it's 31 degrees and windy, and the
    weather does not care that your friends are all in T-shirts."
    Specific (31 degrees, windy, friends in T-shirts) and in a real mom's
    voice, but "put your jacket on" is the single most-written mom line in
    existence, and the detail file shows another entrant already submitted a
    jacket line ("Pakai Jaket, Nanti Masuk Angin"). The judge has seen this
    cluster a hundred times; the twist does not rescue the setup.

B (REJECTED) — the call-me line:
    "Call me the second you get there, call me when you leave, and if your
    phone dies, borrow a stranger's — I didn't raise you to become a
    missing-person poster."
    Strong escalation and a genuinely funny twist (missing-person poster),
    but "call me when you get there" is nearly as common as the jacket line,
    and the punchline turns the joke onto the child instead of staying in the
    mom's voice. The twist is bigger than the line it sits on.

C (CHOSEN) — the ledger line:
    "Because I said so — I said it at 7:04 this morning, I said it again at
    lunch, and I'll say it at dinner too if that plate is still on the
    table."
    Sharpest: most specific (7:04, this morning, lunch, dinner, the plate
    still on the table — five concrete anchors, not one); freshest angle (the
    brief warns never to submit "Because I said so" bare, and this line
    answers that warning by turning the cliche into a timestamped ledger of
    its own repetitions — the line documents itself being repeated, which is
    exactly what "most repeated line" means); most surprising twist (the
    authority line is not an argument-ender but a schedule, and the threat
    lands on a plate, not a punishment); tightest wording (every clause adds
    a new time or a new stake); best fit to the brief (it IS the repeated
    line, repeated three times inside itself, in one sentence, in mom's
    voice, no commentary about the line — it is the line).

The program pins the chosen line and writes it to entry.txt.
"""

import os

# The entry: one line, one sentence, the mom's most repeated line.
ENTRY = (
    "Because I said so \u2014 I said it at 7:04 this morning, "
    "I said it again at lunch, and I'll say it at dinner too "
    "if that plate is still on the table."
)

EXPECTED_CHARS = 144
EXPECTED_WORDS = 33


def gate(line: str) -> None:
    """Refuse anything that is not exactly one sharp line."""
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert len(line) <= 200, "at most 200 characters"
    assert len(line) == EXPECTED_CHARS, "pinned character count"
    assert len(line.split()) == EXPECTED_WORDS, "pinned word count"
    assert line.endswith("."), "one sentence, ending on the plate"
    assert line.count("\u2014") == 1, "one em dash, one pivot from cliche to ledger"
    assert line.count("Because I said so") == 1, "the cliche appears once"
    for beat in ("7:04", "this morning", "lunch", "dinner", "plate"):
        assert beat in line, f"missing beat: {beat}"


def main() -> None:
    gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # Read-back round-trip: what we wrote is what the file holds.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == ENTRY + "\n", "read-back mismatch"


if __name__ == "__main__":
    main()
