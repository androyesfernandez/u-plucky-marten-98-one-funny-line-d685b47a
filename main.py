# One Funny Line — make.fun micro bounty entry (Python 3.13, stdlib only).
#
# Writes exactly one line — the joke — plus a trailing newline to
# /output/entry.txt. The line is the duel-test tournament winner, kept
# verbatim; the guard below only checks its shape (1-200 characters,
# non-blank, single line) so a bad edit can never silently ship a
# different entry. The joke lands in three beats: the therapist, the
# talking plants, and the cactus that answers only in writing.
from pathlib import Path

LINE = (
    "I told my therapist I talk to my plants and she asked if they answer, "
    "so I said only the cactus, and only in writing."
)

if not 1 <= len(LINE) <= 200 or not LINE.strip() or "\n" in LINE:
    raise SystemExit(
        f"line must be a single non-blank line of 1-200 characters "
        f"(got {len(LINE)} characters)"
    )


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Deterministic: the same fixed line, byte for byte, on every run.
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
