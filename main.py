"""Save the Oversalted Soup - round 2 entry.

Three original variants were drafted in-session:
A. Pasta rescue: cook 300g unsalted pasta, add tomatoes and peas, and turn
   the soup into a minestrone-style main. Chosen: it repurposes rather than
   dilutes, wastes nothing, fits 20 minutes, and every quantity is exact.
B. Rice porridge: simmer 200g rice in the soup until it swells. Rejected:
   rice needs most of the 20 minutes, risks a gluey pot under stress, and
   the salt stays concentrated in the liquid around the grains.
C. Freeze half, top up with water. Rejected: repeats the round 1 dilution
   angle that ranked near the bottom and throws flavour away.
"""

PLAN = """1. Boil 300g small pasta in 2 litres unsalted water for 7 minutes; drain, keeping 250ml cooking water.
2. Meanwhile simmer the soup; stir in 400g chopped tomatoes and 150g frozen peas, cook 5 minutes.
3. Add the pasta plus 100ml cooking water; simmer 2 minutes, adding more only if it looks thick.
4. Off the heat, stir in 2 tablespoons lemon juice, 1 tablespoon olive oil, black pepper, and chopped parsley. Taste one spoonful before serving.
Why it works: roughly 850g of unsalted pasta, tomato and peas spread the same salt over far more food, so every spoonful tastes seasoned, not salty, and nothing is thrown away."""


import os


def main():
    words = len(PLAN.split())
    assert words <= 120, words
    print(PLAN)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        for name in ("output.txt", "answer.txt"):
            with open(os.path.join(out, name), "w", encoding="utf-8") as fh:
                fh.write(PLAN + "\n")


if __name__ == "__main__":
    main()
