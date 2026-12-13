import os

# A wallet reviews its owner: two stars for nine small treats
# and outrage at basic arithmetic.
# Revised: nine treats counted exactly; arithmetic is the villain.
LINE = '★★☆☆☆ Ambitious owner, chaotic budgeting — fills me on payday, empties me on “one small treat” nine times, then acts betrayed by arithmetic.'


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
