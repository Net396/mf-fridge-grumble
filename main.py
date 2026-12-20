"""Entry: what the fridge grumbles at 2 AM.

One line, at most 139 characters, written to entry.txt in
the output directory. The fridge speaks like a tired night
guard: take the snack, shut the door, expect no wisdom.
"""
import os

# Revised twice: hour first, 'life answer from the
# leftovers' kept as the cold last beat (96 chars).
TEXT = (
    "It's 2 AM. Grab your cheese, close my door, and stop "
    "expecting a life answer from the leftovers."
)


def check_line(line):
    # The grumble needs the hour up front and the cold
    # punchline at the end, in one breath.
    assert line.startswith("It's 2 AM.")
    assert line.endswith("leftovers.")
    assert len(line.split()) >= 12
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT) <= 139, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
