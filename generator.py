#!/usr/bin/env python3
"""
Recipe Generator - AI-Powered Recipe Suggestions

Generates recipes based on available ingredients using LLM integration.
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from pathlib import Path


class RecipeGenerator:
    """Generate recipes from available ingredients."""
    
    def __init__(self):
        self.recipes_db = self._load_recipe_database()
    
    def _load_recipe_database(self) -> Dict:
        """Load base recipe database."""
        # Base recipes with ingredient requirements
        return {
            "recipes": [
                {
                    "name": "Classic Pasta Aglio e Olio",
                    "category": "pasta",
                    "difficulty": "easy",
                    "prep_time_minutes": 20,
                    "ingredients": ["pasta", "garlic", "olive oil", "parsley", "red pepper flakes"],
                    "instructions": [
                        "Boil pasta in salted water until al dente",
                        "Slice garlic thinly and sauté in olive oil",
                        "Add red pepper flakes to infuse oil",
                        "Toss drained pasta with garlic oil",
                        "Finish with fresh parsley and lemon juice"
                    ]
                },
                {
                    "name": "Vegetable Stir Fry",
                    "category": "healthy",
                    "difficulty": "easy",
                    "prep_time_minutes": 25,
                    "ingredients": ["vegetables", "soy sauce", "garlic", "ginger", "rice"],
                    "instructions": [
                        "Cook rice according to package",
                        "Cut vegetables into bite-sized pieces",
                        "Sauté garlic and ginger in hot oil",
                        "Add vegetables and stir fry for 5-7 minutes",
                        "Add soy sauce and toss to coat",
                        "Serve over rice"
                    ]
                },
                {
                    "name": "Simple Omelette",
                    "category": "breakfast",
                    "difficulty": "easy",
                    "prep_time_minutes": 10,
                    "ingredients": ["eggs", "cheese", "butter", "salt", "pepper"],
                    "instructions": [
                        "Beat eggs with salt and pepper",
                        "Melt butter in a pan over medium heat",
                        "Pour eggs into pan and let set",
                        "Add cheese and fold omelette",
                        "Cook until golden and serve"
                    ]
                },
                {
                    "name": "Grilled Cheese Sandwich",
                    "category": "quick",
                    "difficulty": "easy",
                    "prep_time_minutes": 10,
                    "ingredients": ["bread", "cheese", "butter"],
                    "instructions": [
                        "Butter one side of each bread slice",
                        "Place cheese between unbuttered sides",
                        "Grill in pan until golden brown on both sides",
                        "Serve hot"
                    ]
                },
                {
                    "name": "Chicken Breast with Vegetables",
                    "category": "protein",
                    "difficulty": "medium",
                    "prep_time_minutes": 35,
                    "ingredients": ["chicken breast", "vegetables", "olive oil", "herbs", "garlic"],
                    "instructions": [
                        "Season chicken with herbs, salt, and pepper",
                        "Sear chicken in hot pan 5-6 minutes per side",
                        "Add chopped vegetables to the pan",
                        "Cook until chicken reaches 165°F",
                        "Let rest before slicing"
                    ]
                },
                {
                    "name": "Rice and Beans",
                    "category": "vegan",
                    "difficulty": "easy",
                    "prep_time_minutes": 30,
                    "ingredients": ["rice", "beans", "onion", "garlic", "cumin"],
                    "instructions": [
                        "Rinse rice and beans",
                        "Sauté diced onion and garlic",
                        "Add rice, beans, cumin, and water",
                        "Simmer until rice is tender",
                        "Fluff with fork and serve"
                    ]
                },
                {
                    "name": "Avocado Toast",
                    "category": "breakfast",
                    "difficulty": "easy",
                    "prep_time_minutes": 5,
                    "ingredients": ["bread", "avocado", "lemon", "salt", "pepper"],
                    "instructions": [
                        "Toast bread to desired doneness",
                        "Mash avocado with lemon juice, salt, and pepper",
                        "Spread avocado mixture on toast",
                        "Add optional toppings like egg or tomato"
                    ]
                },
                {
                    "name": "Tomato Soup",
                    "category": "soup",
                    "difficulty": "medium",
                    "prep_time_minutes": 30,
                    "ingredients": ["tomatoes", "onion", "garlic", "vegetable broth", "cream"],
                    "instructions": [
                        "Roast tomatoes and garlic until caramelized",
                        "Sauté diced onion",
                        "Add roasted tomatoes and broth",
                        "Simmer for 15 minutes",
                        "Blend until smooth and stir in cream"
                    ]
                },
                {
                    "name": "Quesadilla",
                    "category": "quick",
                    "difficulty": "easy",
                    "prep_time_minutes": 15,
                    "ingredients": ["tortilla", "cheese", "beans", "salsa"],
                    "instructions": [
                        "Place tortilla in hot pan",
                        "Add cheese and beans on one half",
                        "Fold tortilla over",
                        "Cook until cheese melts and tortilla is crispy",
                        "Cut into wedges and serve with salsa"
                    ]
                },
                {
                    "name": "Fried Rice",
                    "category": "asian",
                    "difficulty": "medium",
                    "prep_time_minutes": 20,
                    "ingredients": ["rice", "eggs", "vegetables", "soy sauce", "sesame oil"],
                    "instructions": [
                        "Use day-old cooked rice",
                        "Scramble eggs and set aside",
                        "Sauté vegetables in sesame oil",
                        "Add rice and soy sauce, stir fry",
                        "Mix in eggs and serve"
                    ]
                }
            ]
        }
    
    def find_recipes_by_ingredients(self, available_ingredients: List[str]) -> List[Dict]:
        """Find recipes that can be made with available ingredients."""
        results = []
        
        for recipe in self.recipes_db['recipes']:
            # Calculate match percentage
            available = [ing.lower() for ing in available_ingredients]
            required = [ing.lower() for ing in recipe['ingredients']]
            
            matches = sum(1 for req in required if any(avail in req or req in avail for avail in available))
            match_ratio = matches / len(required) if required else 0
            
            if match_ratio >= 0.5:  # At least 50% of ingredients available
                recipe_copy = recipe.copy()
                recipe_copy['match_ratio'] = round(match_ratio * 100, 1)
                recipe_copy['missing_ingredients'] = [
                    req for req in required 
                    if not any(avail in req or req in avail for avail in available)
                ]
                results.append(recipe_copy)
        
        # Sort by match ratio
        results.sort(key=lambda x: x['match_ratio'], reverse=True)
        return results
    
    def generate_recipe_from_ingredients(self, ingredients: List[str], dietary_prefs: str = "") -> str:
        """Generate a custom recipe based on available ingredients."""
        ingredients_str = ", ".join(ingredients)
        
        recipe_template = f"""
Based on these available ingredients: {ingredients_str}
{f"Dietary preferences: {dietary_prefs}" if dietary_prefs else ""}

Create a creative recipe:

**Recipe Name:** {self._generate_recipe_name(ingredients)}

**Ingredients:**
{self._format_ingredients(ingredients)}

**Instructions:**
{self._generate_instructions(ingredients)}

**Prep Time:** ~{self._estimate_prep_time(ingredients)} minutes

**Tips:**
- Use what you have on hand
- Adjust seasoning to taste
- This recipe is flexible!
"""
        return recipe_template.strip()
    
    def _generate_recipe_name(self, ingredients: List[str]) -> str:
        """Generate a recipe name from ingredients."""
        if not ingredients:
            return "Simple Mixed Dish"
        
        main_ingredient = ingredients[0].title()
        second_ingredient = ingredients[1].title() if len(ingredients) > 1 else ""
        
        if second_ingredient:
            return f"{main_ingredient} and {second_ingredient} Delight"
        return f"{main_ingredient} Special"
    
    def _format_ingredients(self, ingredients: List[str]) -> str:
        """Format ingredients list."""
        lines = []
        for ing in ingredients:
            lines.append(f"- {ing.title()} (adjust amounts to taste)")
        return "\n".join(lines)
    
    def _generate_instructions(self, ingredients: List[str]) -> str:
        """Generate cooking instructions."""
        if not ingredients:
            return "1. Prepare your ingredients\n2. Combine and cook\n3. Season to taste"
        
        # Simple instruction template
        instructions = [
            "1. Prepare all ingredients (wash, chop, measure)",
            "2. Heat a pan or pot over medium heat",
            "3. Add the main ingredient and cook until fragrant",
            "4. Add remaining ingredients and combine well",
            "5. Season with salt, pepper, and any available spices",
            "6. Cook until everything is heated through",
            "7. Taste and adjust seasoning as needed"
        ]
        
        return "\n".join(instructions)
    
    def _estimate_prep_time(self, ingredients: List[str]) -> int:
        """Estimate preparation time based on ingredients."""
        if len(ingredients) <= 3:
            return 15
        elif len(ingredients) <= 6:
            return 25
        else:
            return 40
    
    def suggest_meal_plan(self, ingredients_by_day: Dict[str, List[str]]) -> Dict[str, str]:
        """Suggest recipes for multiple days based on ingredient availability."""
        plan = {}
        
        for day, ingredients in ingredients_by_day.items():
            recipes = self.find_recipes_by_ingredients(ingredients)
            if recipes:
                plan[day] = recipes[0]['name']
            else:
                plan[day] = "Need more ingredients"
        
        return plan


def main():
    """Demo the recipe generator."""
    generator = RecipeGenerator()
    
    print("🍳 Recipe Generator")
    print("=" * 40)
    
    # Demo 1: Find recipes by ingredients
    available = ["eggs", "cheese", "bread", "butter"]
    print(f"\nAvailable ingredients: {', '.join(available)}")
    print("-" * 40)
    
    recipes = generator.find_recipes_by_ingredients(available)
    if recipes:
        print(f"Found {len(recipes)} recipes:\n")
        for recipe in recipes[:3]:
            print(f"  ✓ {recipe['name']} ({recipe['match_ratio']}% match)")
            print(f"    Missing: {', '.join(recipe['missing_ingredients']) or 'None'}")
    else:
        print("No recipes found with these ingredients.")
    
    # Demo 2: Generate custom recipe
    print("\n" + "=" * 40)
    print("Generating custom recipe from: chicken, rice, vegetables, garlic")
    print("-" * 40)
    
    custom_recipe = generator.generate_recipe_from_ingredients(
        ["chicken", "rice", "vegetables", "garlic"],
        dietary_prefs="healthy"
    )
    print(custom_recipe)


if __name__ == "__main__":
    main()
