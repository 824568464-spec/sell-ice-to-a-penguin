"""Sell Ice to a Penguin in One Line - entry program.

Writes a single pitch line (at most 199 characters) to /output/entry.txt.
"""

ENTRY = "Your neighbors slide on public ice. This is hand-cut, crystal-clear, private ice, the kind leopard seals ask for by name. Own the floe, and every belly-slide becomes a red-carpet entrance."


def main():
    import os
    # Gate: the entry must be 1-199 characters of non-whitespace UTF-8 text.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
