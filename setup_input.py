#!/usr/bin/env python3
"""Recipe Generator - AI-powered recipes from available ingredients."""

import json
from pathlib import Path

# Input format: JSON file with available ingredients
# Users can edit this file to reflect what's in their fridge/pantry

SAMPLE_INPUT = {
    "fridge": ["eggs", "milk", "spinach", "cheese"],
    "pantry": ["rice", "olive oil", "garlic", "onions"],
    "proteins": ["chicken breast"],
    "vegetables": ["bell peppers", "tomatoes"],
    "herbs_spices": ["cumin", "paprika", "salt", "pepper"],
    "dietary_restrictions": [],  # e.g., ["vegetarian", "gluten-free", "dairy-free"]
    "meal_type": "dinner",  # breakfast, lunch, dinner, snack
    "cook_time_minutes": 30,
    "servings": 2
}

# Save example input
INPUT_FILE = Path(__file__).parent / "fridge.json"

if not INPUT_FILE.exists():
    INPUT_FILE.write_text(json.dumps(SAMPLE_INPUT, indent=2))
    print(f"Created sample input file: {INPUT_FILE}")
    print("Edit this file with your available ingredients, then run the generator!")
else:
    print(f"Found existing input: {INPUT_FILE}")
