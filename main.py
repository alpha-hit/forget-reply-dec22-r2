"""Funniest one-line excuse for forgetting to reply to a text (R2 polish).

Candidate lines drafted in-session (all <=120 chars):
1. "Your text hit mid-sneeze, so I replied 'bless you' to my own nose
   and proudly considered the chat handled." (106)
   Rejected: neat self-blessing twist, but no concrete scene or stakes.
2. "I practised my reply in the mirror so well I walked away certain
   you'd already said 'no worries.'" (97)
   Rejected: relatable, yet the mirror-rehearsal angle is familiar.
3. CHOSEN below: an exact time, wet hands, the wrong recipient (a
   shampoo bottle), and a ghosting twist stretched over three days.
   Most specific, freshest, and tightest of the three.
"""

import os

ENTRY = (
    "At 6:12, hands wet, I sent 'sorry, 5 mins' to the shampoo "
    "bottle — it's been ghosting you for three days."
)


def main() -> None:
    # Brief guardrails: one line, at most 120 characters.
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    assert len(ENTRY) <= 120, len(ENTRY)
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
