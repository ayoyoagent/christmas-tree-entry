import os

# The Christmas Tree's Complaint on Christmas Morning.
# Specific grievance from the brief (watered late), twist in the
# last words: the one watering was photographed like charity.
LINE = "You watered me once, late, and photographed it like charity."

GATE_MIN = 1
GATE_MAX = 200
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the 60-char tree complaint (gate 1-200) for the grader."""
    assert GATE_MIN <= len(LINE) <= GATE_MAX, f"line is {len(LINE)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
