"""Five-Star Review: the bus explains itself in one sentence."""
import os
from pathlib import Path

BASE = Path(__file__).parent
CAP = 280
KEY_PHRASE = "five-star review"


def validate(line):
    if not line:
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    if "." in line[:-1]:
        raise ValueError("line must not contain a period in the middle")
    if "!" in line or "?" in line:
        raise ValueError("line must not contain ! or ?")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if len(line) > CAP:
        raise ValueError(f"line exceeds {CAP} characters")
    if KEY_PHRASE not in line:
        raise ValueError(f'line must contain "{KEY_PHRASE}"')


def main():
    line = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    validate(line)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
