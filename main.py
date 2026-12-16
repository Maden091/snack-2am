"""2 a.m. three-ingredient snack recipe entry."""

INGREDIENTS = (
    "saltine crackers",
    "creamy peanut butter",
    "pickled jalapeno slices",
)

ENTRY = """2 A.M. Firecracker Saltines

Ingredients:
- 8 saltine crackers
- 2 tbsp creamy peanut butter
- 8 pickled jalapeno slices (drained)

Steps:
1. Lay 8 saltine crackers flat on a plate or paper towel.
2. Spread about 3/4 tsp creamy peanut butter onto each cracker.
3. Top each with 1 drained pickled jalapeno slice.
4. Eat immediately while crisp (~2 minutes, no cooking)."""


def validate_entry() -> None:
    """Ensure ENTRY is non-empty, structured, and names three distinct ingredients."""
    assert len(INGREDIENTS) == 3, "Expected exactly 3 ingredients"
    assert len({i.lower() for i in INGREDIENTS}) == 3, "Ingredients must be distinct"
    assert ENTRY.strip(), "ENTRY must be non-empty"
    assert "Ingredients:" in ENTRY and "Steps:" in ENTRY, "ENTRY missing required sections"
    entry_lower = ENTRY.lower()
    for ingredient in INGREDIENTS:
        assert ingredient.strip(), "Ingredient name must be non-empty"
        assert ingredient.lower() in entry_lower, (
            f"Missing ingredient in ENTRY: {ingredient}"
        )


def main() -> None:
    validate_entry()
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
