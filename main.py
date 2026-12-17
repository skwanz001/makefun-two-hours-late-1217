"""Two Hours Late, One Perfect Excuse.

Strategy notes, written for this entry:
- The brief wants a text to the boss after oversleeping, at most
  25 words, judged on funny first, then relatable, then original.
- Stock excuses (alarm died, traffic, cat) are the field's floor,
  so the joke needs a scene only an oversleeper recognises.
- The chosen scene: in the dream, the boss already solved the
  morning by granting a day off and a raise. Reality then phones.
- That gives three beats in one breath: flattery, betrayal by the
  real boss, and the panicked sprint with coffee as a peace offer.
- "Demoted" is the sting: the worker loses the dream raise and
  the morning in the same second, which is the relatable panic.
"""

import os

# The exact text message. Kept as one literal so the word count
# and character count are easy to audit against the gate.
MESSAGE = (
    "Sorry boss, dream-you gave me today off and a raise. "
    "Real-you just called, so I'm two hours late, demoted, "
    "sprinting in with coffee."
)


def check_gate(text: str) -> None:
    # Gate from RULES.txt: UTF-8 text of 1 to 180 characters,
    # and the task itself caps the message at 25 words.
    # Failing loudly here beats silently shipping an invalid entry.
    assert 1 <= len(text) <= 180, f"character count {len(text)}"
    assert len(text.split()) <= 25, f"word count {len(text.split())}"
    assert text.strip(), "message must not be only whitespace"


def main() -> None:
    check_gate(MESSAGE)
    # The grader reads /output/entry.txt; create the folder first
    # because a fresh sandbox may not have it yet.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
