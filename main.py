"""Write the Santal 33-inspired entry to /output/entry.txt."""

from pathlib import Path


ENTRY = """Santal 33-Inspired Eau de Parfum (not official)
Inspired-by: creamy sandalwood, cardamom, violet, iris, papyrus, leather, and cedar.

100 g batch (weigh into the bottle in this order):
- Perfumer's alcohol (SDA 40B): 76.5 g
- Australian sandalwood essential oil: 8.5 g
- Virginia cedarwood essential oil: 4 g
- Leather accord: 2.5 g
- Iris/orris accord: 2.5 g
- ISO E Super: 2.5 g
- Cardamom essential oil: 1.5 g
- Papyrus essential oil: 1.5 g
- Violet leaf absolute: 0.5 g

1. Put a clean, dry glass bottle on a digital scale; tare (zero) it.
2. Add ingredients one at a time in listed order, zeroing after each.
3. Cap and swirl gently; label with the date.
4. Macerate 4 weeks in a cool, dark cabinet. Swirl gently daily for week 1.
5. Patch-test 24 h on your inner arm before wearing; stop if irritation occurs.
Safety: Flammable--keep away from flames, sparks, and heat. Avoid eyes; do not swallow. Keep out of reach of children and pets. Use skin-safe, IFRA-compliant materials.
"""


def main() -> None:
    """Create the output directory if needed and write UTF-8 text with one LF."""
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
