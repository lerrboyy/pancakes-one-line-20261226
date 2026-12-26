"""One-line pancake recipe entry.

Writes a single sentence (at most 200 characters) to /output/entry.txt
when run by the grader. For local testing, set OUTPUT_DIR to a scratch
directory; without it, a missing/unwritable /output falls back to
./output/entry.txt. The output directory itself is never removed.
"""

import os
import tempfile

LINE = (
    "Stir 1½c flour, 2T sugar, 2t baking powder, ½t soda+salt, "
    "1¼c buttermilk, 1 yolk, 3T butter; rest lumpy 10min, fold in "
    "whipped white for lift, fry medium-low till bubbles pop, "
    "edges set, flip 1min."
)

# Every element the brief asks for must be present in the line:
# ratio, leavening plus acid, rest, pan heat, flip cue, and the trick.
REQUIRED = (
    "1½c flour",
    "1¼c buttermilk",
    "baking powder",
    "soda",
    "rest lumpy 10min",
    "medium-low",
    "bubbles pop",
    "edges set",
    "whipped white",
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, limit is 200")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be a single line without padding")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    missing = [part for part in REQUIRED if part not in line]
    if missing:
        raise ValueError(f"line is missing required detail: {missing}")


def output_dir() -> str:
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return override
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> None:
    validate(LINE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    # Atomic write: build the file beside its destination, then rename
    # over entry.txt so a reader never sees a partial line.
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(directory, "entry.txt"))
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


if __name__ == "__main__":
    main()
