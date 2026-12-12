"""Write the honest restart popup line to /output/entry.txt."""

from pathlib import Path

POPUP = (
    "Restart required. Mid-sentence, unsaved, one good thought from done"
    " — I picked the worst second on purpose. Save first; tonight is fine."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    assert len(POPUP) <= 199, "popup line over the character limit"
    target.write_text(POPUP, encoding="utf-8")


if __name__ == "__main__":
    main()
