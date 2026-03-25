#!/usr/bin/env python3
"""Recipe Generator CLI - Generate recipes from available ingredients."""

import argparse
import sys
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from models.recipe import (
    load_ingredients, generate_recipe_prompt, parse_recipe_response, save_recipe
)
from setup_input import SAMPLE_INPUT, INPUT_FILE


def cmd_setup(args):
    """Create or reset the fridge.json input file."""
    INPUT_FILE.write_text(str(SAMPLE_INPUT).replace("'", '"').replace("True", "true").replace("False", "false").replace("None", "null"))
    
    # Use json for proper formatting
    import json
    INPUT_FILE.write_text(json.dumps(SAMPLE_INPUT, indent=2))
    
    print(f"✓ Created {INPUT_FILE}")
    print("\nEdit this file with your available ingredients:")
    print(f"  {INPUT_FILE}")
    print("\nThen run: recipe-generator generate")


def cmd_generate(args):
    """Generate a recipe from available ingredients."""
    import json
    import subprocess
    
    # Load ingredients
    try:
        ingredients = load_ingredients(args.input)
    except FileNotFoundError as e:
        print(f"✗ {e}")
        print("\nRun 'recipe-generator setup' first to create the input file.")
        return
    
    # Generate prompt
    prompt = generate_recipe_prompt(ingredients)
    
    print("🍳 Generating recipe based on your ingredients...\n")
    print("=" * 60)
    
    # If user provided a model path or API, use it; otherwise show prompt
    if args.model:
        # Would integrate with vision model or LLM here
        print(f"Using model: {args.model}")
        # For now, generate a sample recipe based on ingredients
        print("\n" + generate_sample_recipe(ingredients))
    else:
        print("📋 Recipe Prompt (ready for AI generation):")
        print("-" * 60)
        print(prompt)
        print("-" * 60)
        print("\nTo actually generate the recipe, integrate with an LLM:")
        print("  recipe-generator generate --model ollama/qwen3.5:35b")
        print("\nOr manually use the prompt above with your preferred AI.")


def generate_sample_recipe(ingredients: dict) -> str:
    """Generate a simple recipe based on available ingredients (fallback)."""
    fridge = ingredients.get("fridge", [])
    proteins = ingredients.get("proteins", [])
    veggies = ingredients.get("vegetables", [])
    pantry = ingredients.get("pantry", [])
    
    # Build a simple recipe based on what's available
    main_protein = proteins[0] if proteins else ("eggs" if "eggs" in fridge else "tofu")
    main_veggies = veggies[:2] if veggies else (fridge[:2] if fridge else ["any vegetables"])
    
    recipe_name = f"{main_protein.title()} and {main_veggies[0].title()} Skillet" if main_veggies else f"{main_protein.title()} Bowl"
    
    return f"""
🍳 {recipe_name}

A quick {ingredients.get('meal_type', 'meal')} using what you have!

**Ingredients:**
- {main_protein}
- {', '.join(main_veggies)}
- {', '.join(pantry[:3]) if pantry else 'olive oil, salt, pepper'}

**Instructions:**
1. Heat olive oil in a large skillet over medium-high heat
2. Cook {main_protein} until browned, about 5-7 minutes
3. Add vegetables and sauté until tender, 3-5 minutes
4. Season with available herbs and spices
5. Serve hot and enjoy!

**Tips:**
- Add rice or quinoa from pantry for a complete meal
- Top with cheese if available
- Adjust seasoning to taste

This is a placeholder recipe. For AI-generated recipes with full instructions,
connect to an LLM with: recipe-generator generate --model ollama/qwen3.5:35b
"""


def cmd_list(args):
    """List available recipes."""
    recipes_dir = Path(__file__).parent.parent / "recipes"
    
    if not recipes_dir.exists():
        print("No recipes found. Generate one with: recipe-generator generate")
        return
    
    recipes = list(recipes_dir.glob("*.json"))
    
    if not recipes:
        print("No saved recipes yet. Generate one with: recipe-generator generate")
        return
    
    print("\n📚 Your Recipes")
    print("-" * 40)
    
    for recipe_file in recipes:
        with open(recipe_file) as f:
            recipe = json.load(f)
        print(f"\n🍽 {recipe.get('name', recipe_file.stem)}")
        if recipe.get('description'):
            print(f"  {recipe['description'][:60]}...")


def cmd_view(args):
    """View a specific recipe."""
    recipes_dir = Path(__file__).parent.parent / "recipes"
    recipe_file = recipes_dir / f"{args.name.lower().replace(' ', '_')}.json"
    
    if not recipe_file.exists():
        print(f"Recipe '{args.name}' not found. Run 'recipe-generator list' to see available recipes.")
        return
    
    with open(recipe_file) as f:
        recipe = json.load(f)
    
    print(f"\n🍽 {recipe.get('name', args.name)}")
    print("-" * 50)
    
    if recipe.get('description'):
        print(f"\n{recipe['description']}\n")
    
    print("Ingredients:")
    for ing in recipe.get('ingredients', []):
        print(f"  • {ing}")
    
    print("\nInstructions:")
    for inst in recipe.get('instructions', []):
        print(f"  {inst}")
    
    if recipe.get('calories'):
        print(f"\nEstimated calories: {recipe['calories']} per serving")
    
    if recipe.get('substitutions'):
        print("\nSubstitutions:")
        for sub in recipe['substitutions']:
            print(f"  → {sub}")
    
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Recipe Generator - Create meals from available ingredients",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  recipe-generator setup                    # Create fridge.json input file
  recipe-generator generate                 # Generate recipe from fridge.json
  recipe-generator generate --model qwen    # Use specific model
  recipe-generator list                     # List saved recipes
  recipe-generator view "chicken stir-fry"  # View specific recipe
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Setup command
    setup_parser = subparsers.add_parser("setup", help="Create input file")
    
    # Generate command
    gen_parser = subparsers.add_parser("generate", help="Generate a recipe")
    gen_parser.add_argument("-i", "--input", help="Input file (default: fridge.json)")
    gen_parser.add_argument("--model", help="LLM model to use for generation")
    
    # List command
    subparsers.add_parser("list", help="List saved recipes")
    
    # View command
    view_parser = subparsers.add_parser("view", help="View a recipe")
    view_parser.add_argument("name", help="Recipe name")
    
    args = parser.parse_args()
    
    if args.command is None:
        parser.print_help()
        return
    
    commands = {
        "setup": cmd_setup,
        "generate": cmd_generate,
        "list": cmd_list,
        "view": cmd_view,
    }
    
    commands[args.command](args)


if __name__ == "__main__":
    main()
