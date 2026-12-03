"""Write the exact street-corn omelette recipe for the make.fun entry."""

from pathlib import Path


RECIPE = """STREET-CORN OMELETTE — Serves 1.
3 large eggs, 1 tbsp cold water, 1/4 tsp fine salt, pinch black pepper, 15 g butter, 60 g charred sweetcorn kernels, 1 tsp chipotle in adobo, chopped, 25 g crumbled cotija, 1 tbsp chopped coriander, 1 lime wedge.
1. Beat eggs, water, salt and pepper 30 seconds until pale and frothy. 2. Melt butter in a 20 cm pan over medium heat, 1 minute, until foaming. 3. Pour in eggs; stir gently with a spatula 20 seconds, then let set 30 seconds. 4. Spoon corn, chipotle and half the cotija over one half; fold and cook 30 seconds more. 5. Slide onto a warm plate, scatter remaining cotija and coriander, squeeze lime over.
Variations: 1) Swap chipotle for 1 diced jalapeño and add 1/2 tsp smoked paprika. 2) Use feta instead of cotija and add 30 g diced avocado.
Tips: 1) Cold water, not milk, keeps the eggs light. 2) Pull the pan off the heat while the top still looks glossy — it finishes cooking on the plate. 3) Char the corn in the dry pan first for smoky edges."""


def main():
    if not 1 <= len(RECIPE.strip()) <= 1000:
        raise ValueError("Recipe must contain between 1 and 1000 characters.")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
