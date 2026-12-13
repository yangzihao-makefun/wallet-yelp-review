import os

# Wallet Yelp entry: the wallet is the reviewer, two stars.
# It keeps the receipts, counts the treats, and files the review
# the owner would never write about himself.
# Revision: two stars, nine treats, arithmetic as villain.
# Would the wallet come back? It has nowhere else to live.
# That is not loyalty, that is upholstery.
LINE = (
    "\u2605\u2605\u2606\u2606\u2606 Ambitious owner, chaotic budgeting \u2014 fills me "
    "on payday, empties me on \u201cone small treat\u201d nine times, then "
    "acts betrayed by arithmetic."
)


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
