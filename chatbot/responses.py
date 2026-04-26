"""
Knowledge base for AgriBot.
Contains categories and predefined responses.
"""

# Dictionary mapping keyword categories to their responses
RESPONSES = {
    "crop": "🌱 CROPS OVERVIEW\n"
            "-----------------\n"
            "- Major Categories:\n  Food crops (rice, wheat), Cash crops (cotton), Plantation (rubber, tea).\n\n"
            "- Kerala's Specialties:\n  Coconut, Rubber, Pepper, Cardamom, and Paddy are widely cultivated.\n\n"
            "- Seasonal Patterns:\n  Kharif (Monsoon-sown, e.g., Rice) and Rabi (Winter-sown, e.g., Wheat).",
    
    "weather": "☀️ WEATHER IMPACTS\n"
               "------------------\n"
               "- Monsoons:\n  Southwest (June-Sept) and Northeast (Oct-Nov) monsoons dictate planting.\n\n"
               "- Extreme Weather:\n  Droughts reduce yield, while untimely floods cause waterlogging.\n\n"
               "- Temperature:\n  Every crop has a specific optimal temperature range for growth.",
    
    "season": "📅 FARMING SEASONS IN INDIA\n"
              "-------------------------\n"
              "1. Kharif (Monsoon):\n   Sown in May-July. Needs high heat and abundant water (e.g., Rice, Maize).\n\n"
              "2. Rabi (Winter):\n   Sown in Oct-Dec. Needs cooler climate and less water (e.g., Wheat, Barley).\n\n"
              "3. Zaid (Summer):\n   Short season between Rabi and Kharif.",
    
    "irrigation": "💧 IRRIGATION & WATER MANAGEMENT\n"
                  "-------------------------------\n"
                  "- Surface Irrigation:\n  Water flows over soil via gravity (Canals, flooding).\n\n"
                  "- Drip Irrigation:\n  Highly efficient. Water drips directly at roots. Best to save water.\n\n"
                  "- Sprinkler Irrigation:\n  Mimics rainfall. Excellent for uneven terrain.",
    
    "soil": "🟤 SOIL TYPES & PROPERTIES\n"
            "-------------------------\n"
            "- Alluvial Soil:\n  Most fertile, found in river basins. Ideal for wheat and paddy.\n\n"
            "- Black Soil:\n  Retains moisture well. The absolute best soil for growing cotton.\n\n"
            "- Laterite Soil:\n  Acidic soil. Good for tea, coffee, and rubber (very common in Kerala).",
    
    "fertilizer": "🧪 FERTILIZERS & NUTRITION\n"
                  "--------------------------\n"
                  "- Essential Nutrients (NPK):\n  Nitrogen (growth), Phosphorus (roots), and Potassium (health).\n\n"
                  "- Organic Fertilizers:\n  Compost, Cow dung. Improves soil structure long-term.\n\n"
                  "- Chemical Fertilizers:\n  Urea, DAP. Acts quickly, but overuse destroys soil quality.",
    
    "pest": "🐛 PEST & DISEASE CONTROL\n"
            "-------------------------\n"
            "- Integrated Pest Management (IPM):\n  Combining biological, cultural, and chemical tools.\n\n"
            "- Biological Control:\n  Using natural predators like Ladybugs or Neem oil sprays.\n\n"
            "- Chemical Pesticides:\n  Use only when necessary, in proper dosage to avoid toxicity.",
    
    "farming": "🚜 FARMING METHODS\n"
               "------------------\n"
               "- Traditional Farming:\n  Relies on natural monsoon, indigenous seeds, and manual tools.\n\n"
               "- Modern Farming:\n  Uses High Yielding Variety (HYV) seeds, tractors, and fertilizers.\n\n"
               "- Organic Farming:\n  Zero synthetic chemicals used to preserve the ecosystem.",
    
    "harvest": "🌾 HARVESTING & STORAGE\n"
               "----------------------\n"
               "- Harvesting:\n  Must be timed perfectly to prevent shattering and yield loss.\n\n"
               "- Post-Harvest Drying:\n  Moisture content must be reduced to prevent fungal growth.\n\n"
               "- Protection:\n  Requires grain silos or rodent-proof cold storage facilities.",
    
    "help": "Here are the topics I can help with:\n"
            "🌱 Crops\n"
            "🌞 Weather & Seasons\n"
            "💧 Irrigation\n"
            "🟤 Soil\n"
            "🧪 Fertilizers\n"
            "🐛 Pest Control\n"
            "🚜 Farming Methods\n"
            "🌾 Harvesting & Storage\n\n"
            "Just ask me a question about any of these!",
            
    "about": "I am AgriBot 🌱. I'm here to answer your basic agriculture questions. Type 'help' to see what I know, or 'exit' to leave.",
    "goodbye": "Goodbye! Have a great day and happy farming! 🌾",
    "fallback": "Sorry, I didn't understand. Type 'help' to see available topics, or try using simpler keywords like 'crop', 'soil', or 'water'."
}
