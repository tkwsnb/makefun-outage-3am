from pathlib import Path

STATUS_UPDATE = (
    "We're down, we're awake, and the fix is already brewing stronger than the coffee."
)
REASSURANCE = "Back soon; your data is safe and so are we."
ENTRY_TEXT = " ".join((STATUS_UPDATE, REASSURANCE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
