#!/usr/bin/env python3
"""Recipe generation logic using prompt engineering."""

import json
from pathlib import Path
from typing import Optional

def load_ingredients(input_file: Optional[str] = None) -> dict:
    """Load available ingredients from JSON file."""
    if input_file:
        path = Path(input_file)
    else:
        path = Path(__file__).parent.parent / "fridge.json"
    
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")
    
    with open(path) as f:
        return json.load(f)

def generate_recipe_prompt(ingredients: dict) -> str:
    """Generate a prompt for the AI to create a recipe."""
    fridge = ", ".join(ingredients.get("fridge", []))
    pantry = ", ".join(ingredients.get("pantry", []))
    proteins = ", ".join(ingredients.get("proteins", []))
    vegetables = ", ".join(ingredients.get("vegetables", []))
    herbs = ", ".join(ingredients.get("herbs_spices", []))
    
    restrictions = ingredients.get("dietary_restrictions", [])
    meal_type = ingredients.get("meal_type", "dinner")
    cook_time = ingredients.get("cook_time_minutes", 30)
    servings = ingredients.get("servings", 2)
    
    restrictions_str = f"\n- Must be {'; '.join(restrictions)}" if restrictions else ""
    
    prompt = f"""Create a delicious {meal_type} recipe that uses the following ingredients:

**Fridge:** {fridge or "none"}
**Pantry:** {pantry or "none"}
**Proteins:** {proteins or "none"}
**Vegetables:** {vegetables or "none"}
**Herbs/Spices:** {herbs or "none"}

Constraints:
- Cooking time: {cook_time} minutes or less
- Servings: {servings}
{restrictions_str}

Please provide:
1. Recipe name
2. Brief description
3. Complete ingredient list (with quantities)
4. Step-by-step instructions
5. Estimated calories per serving
6. Tips for substitutions if needed

Focus on maximizing the ingredients I have available. If I'm missing a key ingredient, suggest a common substitution."""
    
    return prompt

def parse_recipe_response(response_text: str) -> dict:
    """Parse the AI's recipe response into structured format."""
    # Simple parser - in production, use LLM to return JSON
    recipe = {
        "name": "",
        "description": "",
        "ingredients": [],
        "instructions": [],
        "calories": 0,
        "substitutions": []
    }
    
    lines = response_text.strip().split("\n")
    current_section = None
    instruction_num = 0
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Detect sections
        lower = line.lower()
        if "recipe name" in lower or line.startswith("#"):
            if line.startswith("#"):
                recipe["name"] = line.lstrip("# ").strip()
            elif ":" in line:
                recipe["name"] = line.split(":", 1)[1].strip()
        elif "description" in lower:
            if ":" in line:
                recipe["description"] = line.split(":", 1)[1].strip()
        elif "ingredient" in lower:
            current_section = "ingredients"
        elif "instruction" in lower or "step" in lower:
            current_section = "instructions"
            if ":" in line:
                instruction_num = 1
                instr_text = line.split(":", 1)[1].strip()
                if instr_text:
                    recipe["instructions"].append(f"{instruction_num}. {instr_text}")
                    instruction_num += 1
        elif "calorie" in lower:
            if ":" in line:
                try:
                    num = int("".join(filter(str.isdigit, line.split(":", 1)[1])))
                    recipe["calories"] = num
                except:
                    pass
        elif "substitut" in lower or "tip" in lower:
            current_section = "substitutions"
        
        # Add content to current section
        elif current_section == "ingredients" and "-" in line:
            item = line.lstrip("- ").strip()
            if item and not any(x in item.lower() for x in ["ingredient", "list", "for", "servings"]):
                recipe["ingredients"].append(item)
        elif current_section == "instructions":
            if line and not any(x in line.lower() for x in ["instruction", "step", "method", "procedure"]):
                if not line[0].isdigit():
                    instruction_num += 1
                    line = f"{instruction_num}. {line}"
                recipe["instructions"].append(line)
                instruction_num = max(instruction_num, 1)
        elif current_section == "substitutions" and "-" in line:
            item = line.lstrip("- ").strip()
            if item and len(item) > 3:
                recipe["substitutions"].append(item)
    
    return recipe

def save_recipe(recipe: dict, output_file: str = None):
    """Save recipe to file."""
    if output_file is None:
        output_file = Path(__file__).parent.parent / "recipes" / f"{recipe['name'].lower().replace(' ', '_')}.json"
    else:
        output_file = Path(output_file)
    
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, "w") as f:
        json.dump(recipe, f, indent=2)
    
    return output_file
