import os
import sys

RECIPE = (
    "Midnight Honey-Butter Cinnamon Toast\n"
    "\n"
    "Toast 1 slice of bread until golden at the edges. Spread with soft butter "
    "while still warm so it melts into the crumb. Drizzle with honey, dust with "
    "cinnamon, and finish with a pinch of flaky salt. The salt is the trick: it "
    "makes the honey taste deeper and the cinnamon warmer. Cut the toast diagonally "
    "so the honey pools along the cut. Eat standing up in the "
    "dark kitchen, straight off the board. No plate, no waiting."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    return 0

if __name__ == "__main__":
    sys.exit(main())
