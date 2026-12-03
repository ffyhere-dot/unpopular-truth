"""One Sentence, One Unpopular Truth — make.fun entry.

Writes one line — a brutally honest, slightly unpopular truth about
the internet — to /output/entry.txt (or ./output/entry.txt when run
locally without a sandbox /output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
judge grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (one sentence, a brutally honest
# slightly unpopular truth about everyday life, work or the internet,
# at most 200 characters — with each candidate on a different premise,
# not just a rewording); the winner was picked over the rest:
# 1. "Nobody reads the article; everyone just scrolls to the comments
#    to find out what to think." (90 chars; the reader catches
#    themselves outsourcing their opinion to the comments — the sting
#    is in "what to think". WINNER — see below.)
# 2. "Most meetings exist so nobody has to be the one who actually
#    decides anything." (78 chars; the meeting as a place where
#    decisions go to be postponed. Sharp, but "meetings are pointless"
#    is the most recycled unpopular work truth there is.)
# 3. "Nobody is too busy to reply; you're just not important enough
#    to interrupt what they're doing." (94 chars; the cruelest of the
#    five, but "nobody is too busy" is already a set phrase, so it
#    risks reading as recycled.)
# 4. "The gym isn't where you get fit; it's where you pay every
#    month to feel guilty about not going." (95 chars; a clean
#    reversal — the product is guilt, not fitness — but it only lands
#    on people holding an unused gym membership.)
# 5. "Adults don't know what they're doing either; they just learned
#    to say it with confidence." (89 chars; warm and relieving, but
#    it comforts rather than stings, so it is closer to a safe
#    platitude than a brutally honest truth.)
# Winner: #1. It is the only candidate with no weak spot against the
# judge's five criteria: a one-sentence truth about the internet; it
# rings true the moment it is read, because every reader has done
# exactly this; it says what people half know but rarely admit — that
# they let the comments decide their opinion — rather than a safe
# platitude or advice; it is tightly worded in plain words, easy to
# repeat to a friend the next day; and the phrasing is fresh, turning
# the familiar "nobody reads the article" setup on "what to think"
# instead of the expected "what happened".
LINE = "Nobody reads the article; everyone just scrolls to the comments to find out what to think."

MAX_CHARS = 200

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def write_entry(path: str) -> str:
    """Write LINE to path; fall back to ./output if /output is not writable.

    choose_output_path only proves the directory can be created, not
    that the file can be written (e.g. a read-only /output mount), so
    a failed write retries once in the local fallback directory
    instead of crashing. Returns the path actually written.
    """
    try:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)
    except OSError:
        if os.path.dirname(path) == OUTPUT_DIR:
            os.makedirs(FALLBACK_DIR, exist_ok=True)
            path = os.path.join(FALLBACK_DIR, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(LINE)
        else:
            raise
    os.chmod(path, 0o644)
    return path


def main() -> int:
    try:
        path = write_entry(choose_output_path())
    except OSError:
        fallback = os.path.join(FALLBACK_DIR, "entry.txt")
        print(
            f"error: cannot write entry to {OUTPUT_DIR} or {fallback}",
            file=sys.stderr,
        )
        return 1

    # Read-back verification: the graded file must hold exactly the
    # rehearsed truth, 1-200 characters, a single line, and not only
    # whitespace — the same checks the sealed gate applies. The
    # judge's brief also requires the entry to be a single sentence,
    # so verify it ends with a full stop and contains no other
    # sentence-ending punctuation (a second full stop, "!" or "?")
    # anywhere in the entry.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not written.endswith("."):
        print("error: entry is not a single complete sentence", file=sys.stderr)
        return 1
    if written.count(".") != 1:
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    # A second sentence could also end in "!" or "?" without adding a
    # full stop, so the count above would miss it — reject those
    # terminators anywhere in the entry. The brief asks for one plain
    # declarative sentence, not a question or exclamation dressed as
    # one, and the winning line contains neither.
    if "!" in written or "?" in written:
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
