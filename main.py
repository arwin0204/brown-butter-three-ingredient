"""Write the one-line entry for make.fun's "The 3-Ingredient Home Recipe That Tastes Expensive" bounty."""
import os
from pathlib import Path

ENTRY = 'Melt butter till amber and hazelnut-sweet, swirl in hot spaghetti with a splash of its cooking water, bury in parmesan: glossy, nutty, absurdly luxurious.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
