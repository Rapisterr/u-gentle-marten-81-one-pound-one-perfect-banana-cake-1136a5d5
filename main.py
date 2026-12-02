"""One Pound, One Perfect Banana Cake -- make.fun entry.

Writes the complete recipe text (998 characters, UTF-8) to /output/entry.txt.
Reads nothing from the working directory; performs no other file I/O.
"""

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454g) each: flour, butter, sugar, eggs (~9), very ripe bananas (4-5, black-spotted).
Heat oven to 175C (350F). Grease and line a 23cm loaf tin.
Cream butter and sugar 4 min till pale. Beat in eggs one by one, then mashed bananas and 1 tsp vanilla. Fold in flour, 1 tsp (5g) baking soda and a pinch of salt - stop as soon as no dry streaks show.
Bake 55-65 min, until a skewer comes out clean and the top springs back. Cool 10 min in tin, then on a rack.
The crumb is dense and custardy, the edges buttery, the kitchen full of caramelised banana, brown sugar and vanilla.
VARIATIONS: (1) Chocolate: fold in 100g dark chips + 1 tbsp cocoa. (2) Walnut streusel: scatter 60g chopped walnuts + 2 tbsp brown sugar on top before baking.
TIPS: (1) Use black-spotted bananas - underripe ones bake dry and bland. (2) Never overmix after the flour goes in, or the loaf turns tough and sinks. (3) Tent foil at 40 min if the top darkens early, so the middle finishes without burning."""


def main():
    # Gate: the entry must be 1-1000 characters of UTF-8 text.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
