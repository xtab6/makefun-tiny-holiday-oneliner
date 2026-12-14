"""Name a Tiny Holiday for Today — make.fun program/v1 entry.

Writes one tiny invented holiday (name plus a one-line way to celebrate
it, at most 140 characters) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    'Borrowed Brave Day: text a friend, "lend me some brave," then do '
    "the small scary thing you've been putting off before they reply."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    targets = [Path("/output/entry.txt"), Path("output/entry.txt")]
    last_error: OSError | None = None
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
            return
        except OSError as error:  # /output is absent outside the grader
            last_error = error
    raise SystemExit(f"could not write entry: {last_error}")


if __name__ == "__main__":
    main()
