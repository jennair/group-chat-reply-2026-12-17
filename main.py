"""Group-chat reply entry: the trap that ends the argument.

Mechanism note: instead of winning the argument, the reply makes
continuing it the losing move. The next person to type must
apologize first and buy dinner for all 14 members, and the saved
screenshot locks the rule in as evidence nobody can edit away.
Marcus is named because his typing bubble is already showing, so
the trap has its first volunteer before anyone dares to send a
message. Silence becomes the only safe move, which is exactly how
the argument ends. The entry text is 22 words and 133 characters,
inside the 25-word and 280-character gate. Revision note: dinner
for 14 was kept over a cash amount because a shared meal makes the
whole group a witness to whoever breaks the silence first.
"""

import os
from pathlib import Path

TEXT = (
    "Next person to type apologizes first and buys dinner for all "
    "14 of us. Screenshot saved. Marcus, your typing bubble just "
    "volunteered."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
