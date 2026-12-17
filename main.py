"""Entry for The Perfect Iced Matcha Latte in Grams competition."""

ENTRY_TEXT = "Iced Matcha Latte, in grams (one glass)\n1. Sift 3 g ceremonial matcha into a bowl; add 45 g water at 75 C and whisk 15 s in a fast W until frothy, no clumps.\n2. Stir in 10 g simple syrup while warm so it fully dissolves.\n3. Fill a glass with 90 g ice, pour 130 g cold milk over.\n4. Pour the matcha over the back of a spoon onto the milk so it floats green; stir and drink.\nTip: 75 C is the taste switch — hot enough to open the flavor, cool enough to stay sweet and grassy, never bitter."


def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()