"""Golden Hour at the Kitchen Table - a J'adore-inspired home blend."""

import os

LIMIT = 900

ENTRY = (
    "Golden Hour at the Kitchen Table (10 ml roll-on, inspired by J'adore)\n"
    "You need: 8 ml perfumer's alcohol (or fractionated coconut oil), a 10 ml "
    "amber roller bottle, droppers.\n"
    "BASE first: vanilla 6 drops, musk accord 5, cedarwood 3, blackberry 2. "
    "Swirl; this warm floor holds everything.\n"
    "HEART next: jasmine 6, rose 4, lily of the valley 4, freesia 3, tuberose 2, "
    "orchid 2, plum 2, violet 1. Sunlit garden, not soap; if tuberose shouts, "
    "halve it next batch.\n"
    "TOP last: pear 5, mandarin 4, bergamot 4, melon 3, peach 3, magnolia 2. "
    "Cap, shake 20 seconds, top up with alcohol.\n"
    "Rest dark and cool 2-4 weeks, shaking every few days; week one is edges, "
    "week three turns golden and round. Patch-test inside the elbow 24 hours "
    "before wearing; label with the date. Dab wrists and neck, never rub. "
    "Bright fruit, white flowers, vanilla-musk warmth: late-afternoon light, "
    "bottled."
)


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
