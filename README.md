# Recipe Generator 🍳

AI-powered recipe generation from your available ingredients.

## Features

- **Ingredient-based recipes** - Generate meals from what you have
- **Flexible input** - Specify fridge, pantry, proteins, vegetables, herbs
- **Dietary restrictions** - Support for vegetarian, gluten-free, etc.
- **Customizable** - Set meal type, cook time, servings
- **Saved recipes** - Store generated recipes for later use

## Installation

```bash
cd /home/nvidia/.openclaw/workspace/recipe-generator
export PYTHONPATH=/home/nvidia/.openclaw/workspace/recipe-generator:$PYTHONPATH
```

## Usage

### 1. Setup your ingredients

```bash
recipe-generator setup
```

This creates `fridge.json` with your available ingredients:

```json
{
  "fridge": ["eggs", "milk", "spinach", "cheese"],
  "pantry": ["rice", "olive oil", "garlic", "onions"],
  "proteins": ["chicken breast"],
  "vegetables": ["bell peppers", "tomatoes"],
  "herbs_spices": ["cumin", "paprika", "salt", "pepper"],
  "dietary_restrictions": [],
  "meal_type": "dinner",
  "cook_time_minutes": 30,
  "servings": 2
}
```

Edit this file to reflect what's actually in your kitchen!

### 2. Generate a recipe

```bash
# Basic generation (shows prompt for manual AI use)
recipe-generator generate

# With an LLM for automatic generation
recipe-generator generate --model ollama/qwen3.5:35b
```

### 3. View saved recipes

```bash
recipe-generator list
recipe-generator view "chicken stir-fry"
```

## Input Format

| Field | Description | Example |
|-------|-------------|---------|
| `fridge` | Perishable items | `["eggs", "milk", "spinach"]` |
| `pantry` | Shelf-stable items | `["rice", "olive oil", "pasta"]` |
| `proteins` | Main protein sources | `["chicken", "tofu", "beans"]` |
| `vegetables` | Fresh/frozen veggies | `["broccoli", "carrots", "peppers"]` |
| `herbs_spices` | Seasonings | `["garlic", "cumin", "oregano"]` |
| `dietary_restrictions` | Dietary needs | `["vegetarian", "gluten-free"]` |
| `meal_type` | Meal category | `breakfast`, `lunch`, `dinner`, `snack` |
| `cook_time_minutes` | Max cooking time | `30` |
| `servings` | Number of servings | `4` |

## Output

Generated recipes include:
- Recipe name and description
- Complete ingredient list with quantities
- Step-by-step instructions
- Estimated calories
- Substitution tips

## Future Enhancements

- [ ] Integration with vision model for photo-based ingredient detection
- [ ] Recipe recommendations based on past preferences
- [ ] Grocery list generation from missing ingredients
- [ ] Meal planning for the week
- [ ] Recipe ratings and favorites
- [ ] Export to PDF or cooking app

## Examples

### Quick Stir-Fry
```bash
# Edit fridge.json with: stir-fry vegetables, soy sauce, rice, chicken
recipe-generator generate
```

### Vegetarian Breakfast
```json
{
  "fridge": ["eggs", "cheese", "spinach", "tomatoes"],
  "pantry": ["bread", "olive oil"],
  "proteins": [],
  "vegetables": [],
  "herbs_spices": ["salt", "pepper", "paprika"],
  "dietary_restrictions": ["vegetarian"],
  "meal_type": "breakfast",
  "cook_time_minutes": 15,
  "servings": 2
}
```

## License

MIT - Feel free to use and modify
