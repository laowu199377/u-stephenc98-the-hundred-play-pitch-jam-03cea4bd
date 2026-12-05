"""Write the Hundred-Play Pitch Jam entry to /output/entry.txt."""

import os

ENTRY = """Name: High-Water Garden
Hook: Grow a rooftop garden while the city floods below you — every seed is a gamble against the rising water.
Core loop: In the first 30 seconds you pick three seeds from the day's hand, plant them in wet soil, and race the tide timer to harvest before the water takes the lowest beds.
Why replay: Each dawn deals a new seed hand, a new tide height and a new storm forecast, and the plants you save become heirloom seeds with new traits for the next garden."""

def main():
    lines = ENTRY.split("\n")
    assert len(lines) == 4, f"expected exactly 4 lines, got {len(lines)}"
    assert 1 <= len(ENTRY) <= 800, f"chars out of gate: {len(ENTRY)}"
    assert len(ENTRY.split()) <= 120, f"words over cap: {len(ENTRY.split())}"
    assert ENTRY.strip(), "entry is only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars, {len(ENTRY.split())} words, "
          f"{len(lines)} lines to {path}")

if __name__ == "__main__":
    main()
