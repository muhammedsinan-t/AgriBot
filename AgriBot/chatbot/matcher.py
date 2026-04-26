"""
Keyword matcher module for AgriBot.
Maps processed input to known response categories.
"""

from .responses import RESPONSES

# Mapping keywords to response categories
KEYWORD_MAP = {
    # Crop
    "crop": "crop", "crops": "crop", "rice": "crop", "wheat": "crop", "paddy": "crop",
    
    # Weather & Seasons
    "weather": "weather", "rain": "weather", "rainfall": "weather", "climate": "weather",
    "drought": "weather", "flood": "weather", 
    "season": "season", "kharif": "season", "rabi": "season",
    
    # Irrigation
    "irrigation": "irrigation", "water": "irrigation", "watering": "irrigation", 
    "drip": "irrigation", "sprinkler": "irrigation",
    
    # Soil
    "soil": "soil", "land": "soil", "mud": "soil", "fertility": "soil",
    "alluvial": "soil", "laterite": "soil", 
    
    # Fertilizer
    "fertilizer": "fertilizer", "fertilizers": "fertilizer", "manure": "fertilizer",
    "organic": "fertilizer", "chemical": "fertilizer", "compost": "fertilizer",
    
    # Pest Control
    "pest": "pest", "pests": "pest", "insect": "pest", "insects": "pest",
    "pesticide": "pest", "pesticides": "pest", "disease": "pest",
    
    # Farming Methods
    "farming": "farming", "agriculture": "farming", "method": "farming",
    "traditional": "farming", "modern": "farming",
    
    # Harvesting & Storage
    "harvest": "harvest", "harvesting": "harvest", "storage": "harvest", "store": "harvest",
    
    # General Commands
    "help": "help", "topics": "help",
    "about": "about", "who": "about",
    "exit": "goodbye", "quit": "goodbye", "bye": "goodbye", "goodbye": "goodbye"
}

def get_response(cleaned_text: str) -> str:
    """
    Finds the appropriate response based on keywords in the cleaned text.
    Returns the mapped response or the fallback.
    """
    words = cleaned_text.split()
    
    # First pass: check for exact multi-word matches or single word matches
    for word in words:
        if word in KEYWORD_MAP:
            category = KEYWORD_MAP[word]
            return RESPONSES.get(category, RESPONSES["fallback"])
            
    # Check compound words like "black soil"
    if "black soil" in cleaned_text:
        return RESPONSES["soil"]
            
    # If no keywords matched, try to find a "Did you mean?" suggestion
    suggestion = get_suggestion(words)
    if suggestion:
        return f'{RESPONSES["fallback"]}\n\n💡 Did you mean something about "{suggestion}"?'
        
    return RESPONSES["fallback"]

def get_suggestion(words: list) -> str:
    """
    Basic suggestion logic based on partial word matches.
    """
    for word in words:
        if len(word) >= 4:
            for kw in KEYWORD_MAP.keys():
                # Simple substring check for partial matches (e.g. 'fert' -> fertilizer)
                if word in kw or kw in word:
                    # Return the category representation of the matched keyword
                    return KEYWORD_MAP.get(kw, kw)
    return ""
