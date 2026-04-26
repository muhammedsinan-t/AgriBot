"""
Input processor module for AgriBot.
Handles text cleaning and normalization.
"""

import string

def clean_input(user_input: str) -> str:
    """
    Cleans the user input by converting it to lowercase and removing punctuation.
    """
    # Convert to lowercase
    user_input = user_input.lower().strip()
    
    # Remove punctuation
    cleaned = user_input.translate(str.maketrans('', '', string.punctuation))
    
    return cleaned
