# Warning label filed by the machine that kept the count.
# Four thousand ignored notifications, one honest label:
# the consequences are not late, they were muted.
# Filed under: human, handle with low expectations.

from os import environ as _environ
from pathlib import Path as _Path

LABEL_TEXT = (
    "WARNING: This human ignored 4,096 notifications today, so the "
    "consequences will arrive disguised as a surprise update."
)


def write_label() -> str:
    """Write the one-sentence warning label and return it."""
    assert LABEL_TEXT.startswith("WARNING:")
    assert 1 <= len(LABEL_TEXT) <= 200
    output_dir = _Path(_environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LABEL_TEXT, encoding="utf-8")
    return LABEL_TEXT


if __name__ == "__main__":
    print(write_label())
