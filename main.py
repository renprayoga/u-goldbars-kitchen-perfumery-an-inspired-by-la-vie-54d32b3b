"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Built only from the fragrance's public notes. Writes the recipe to
/output/entry.txt (falling back to ./entry.txt) and prints it.
"""

import os

RECIPE = (
    "Sweet Iris Kitchen Batch — original inspired-by La Vie Est Belle "
    "blend from its public notes; 30.00 g, 18% EDP.\n"
    "Weigh these fragrance accords into a glass bottle (0.1 g scale). "
    "Top: blackcurrant 0.50 g, pear 0.80 g. "
    "Heart: iris 0.60 g, jasmine 0.70 g, orange blossom 0.50 g. "
    "Base: praline 0.90 g, vanilla 0.70 g, patchouli 0.30 g, "
    "tonka bean 0.40 g. "
    "Concentrate: 5.40 g — juicy fruit, powdery iris and white flowers "
    "over a sweet praline-vanilla-tonka base.\n"
    "Swirl 1 minute; rest 48 hours. Add perfumer's alcohol 24.60 g "
    "(30.00 g total), cap, shake 30 seconds. Macerate 3 weeks cool and "
    "dark, shaking every few days; rest 2 days, coffee-filter into a "
    "spray bottle, label with the date.\n"
    "Patch test: spray once on your inner arm, wait 24 hours, and do "
    "not wear it if the skin reacts."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)
    print(f"\n[{len(RECIPE)} characters -> {path}]")


if __name__ == "__main__":
    main()
