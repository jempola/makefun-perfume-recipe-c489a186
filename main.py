"""Write a short DIY inspired-by perfume recipe to /output/entry.txt."""

import os

RECIPE = """Orange-Rose Sparkle (inspired-by, ~10 ml spray)
Need: 8 ml perfumer's alcohol or high-proof vodka, clean 10 ml spray bottle, dropper.
Top: 6 drops Sicilian/sweet orange oil, 4 bergamot FCF oil.
Heart: 5 May rose oil, 4 jasmine oil, 3 lychee fragrance oil.
Base: 3 patchouli oil, 2 vetiver oil, 3 vanilla fragrance oil, 2 white musk fragrance oil.
1) Add base to bottle, swirl 10 sec. Add heart, swirl. Add top last.
2) Pour in alcohol, cap, shake gently 20 sec. Label with date.
3) Rest in a dark drawer 24-48 h, shake once daily. Use within 3 months.
Twist: base-first layering anchors the citrus, while lychee bridges orange into rose - juicy and bright first, warm and musky as it dries, never soapy.
Patch-test inner arm; keep this dilution and avoid sun on sprayed skin."""


def main() -> None:
    text = RECIPE.strip()
    assert text, "recipe must be non-blank"
    assert 1 <= len(text) <= 800, f"recipe must be 1-800 chars, got {len(text)}"
    for layer in ("Top:", "Heart:", "Base:"):
        assert layer in text, f"recipe is missing its {layer} layer"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
