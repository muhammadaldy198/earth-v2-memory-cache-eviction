"""Planet Earth v2.0: Memory Cache Eviction.

Writes the v2.0 patch note to /output/entry.txt.
"""

from pathlib import Path

PATCH_NOTE = (
    "Known issue: brain storage is full; learning a coworker's name "
    "now evicts one childhood phone number."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PATCH_NOTE + "\n", encoding="utf-8")
    output.chmod(0o644)


if __name__ == "__main__":
    main()
