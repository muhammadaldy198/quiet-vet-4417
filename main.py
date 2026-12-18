"""Cat resignation, third mechanism.

Red-dot counsel is the READY duel benchmark.
This one is betrayal with a witness: a second
cat, called the replacement, in front of the vet,
who wrote it down. The cat is not quitting over
food. It is quitting over documentation.
"""

import os

TEXT = (
    "I resign. You bought a second cat and called it my replacement "
    "in front of the vet, who now has it in writing."
)


def main() -> None:
    """Emit the gated resignation."""
    assert 1 <= len(TEXT) <= 200 and len(TEXT.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
