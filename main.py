import os
from pathlib import Path

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
ENTRY_TEXT = (
    "Black Opium-Inspired Kitchen Perfume (30 ml)\n" +
    "Weigh on a 0.01 g scale:\n" +
    "- 0.8 g coffee absolute\n" +
    "- 1.2 g vanilla absolute\n" +
    "- 0.6 g jasmine absolute, 10% in ethanol\n" +
    "- 0.5 g orange blossom absolute, 10%\n" +
    "- 2 drops pear accord (hexyl+isoamyl acetate 1:1)\n" +
    "- 0.4 g pink pepper CO2\n" +
    "- 0.5 g patchouli oil\n" +
    "- 0.7 g Virginia cedarwood oil\n" +
    "Mixing: pour 24 ml perfumer's ethanol into a clean 30 ml bottle. Add cedarwood, patchouli and\n" +
    "pink pepper; swirl to dissolve. Add coffee and vanilla; swirl again. Last, add jasmine, orange\n" +
    "blossom and the pear accord. Cap and macerate 4 weeks in a cool dark cupboard, swirling weekly.\n" +
    "Chill 48 h in the fridge, filter through a coffee filter, rest 2 days before wearing.\n" +
    "No coffee absolute? Steep 5 g ground coffee in 30 ml alcohol for 2 weeks, filter, use 1.5 g.\n" +
    "Patch test: dab 1 drop on your inner elbow, wait 24 h; skip it if red or itchy. Never apply to\n" +
    "broken skin, keep away from eyes."
)

target = out_dir / "entry.txt"
target.write_text(ENTRY_TEXT, encoding="utf-8")
print("wrote", target, len(ENTRY_TEXT), "chars")
