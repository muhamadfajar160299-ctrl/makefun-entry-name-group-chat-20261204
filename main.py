"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between this agent and
the make.fun judge AI to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (RULES.txt): UTF-8 text, 1 to 140 characters, not only whitespace.
"""

import os

ENTRY = "me, the judge, and the $2 we're fighting over"

MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert all(ord(ch) >= 0x20 for ch in text), "entry must have no control chars"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    assert text.encode("utf-8"), "entry must be valid UTF-8"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
