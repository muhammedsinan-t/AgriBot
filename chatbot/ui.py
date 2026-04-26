"""
UI module for AgriBot.
Handles text formatting, banners, loaders, and displaying messages.
"""

import time
import sys

def print_banner():
    """Prints the welcome banner with an agriculture theme."""
    banner = """
======================================================
     🌱  Welcome to AgriBot - Your Farming Guide  🚜     
======================================================
"""
    print(banner)

def print_help_menu():
    """Prints the help menu with topics."""
    print("\n" + "="*50)
    print("🌾 SUPPORTED TOPICS 🌾")
    print("="*50)
    print(" 🔹 Crops (e.g., 'What crops grow in Kerala?')")
    print(" 🔹 Weather & Seasons (e.g., 'Impact of drought')")
    print(" 🔹 Irrigation (e.g., 'Types of irrigation')")
    print(" 🔹 Soil (e.g., 'Types of soil')")
    print(" 🔹 Fertilizers (e.g., 'Organic vs chemical')")
    print(" 🔹 Pest Control (e.g., 'How to control pests')")
    print(" 🔹 Farming Methods (e.g., 'Modern farming')")
    print(" 🔹 Harvesting & Storage (e.g., 'Harvest methods')")
    print("="*50)
    print("💡 Type 'help' anytime to see this menu.")
    print("❌ Type 'exit' to close the chatbot.")
    print("="*50 + "\n")

def simulate_typing(text: str, delay: float = 0.02):
    """Simulates typing effect for bot responses."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # newline

def print_bot_message(message: str):
    """Outputs a formatted bot message."""
    print(f"\n🚜 AgriBot: ", end="")
    simulate_typing(message)
    print("-" * 50)

def print_loading():
    """Simple dots animation for loading effect."""
    sys.stdout.write("AgriBot is thinking")
    for _ in range(3):
        sys.stdout.write(".")
        sys.stdout.flush()
        time.sleep(0.3)
    sys.stdout.write("\r" + " " * 30 + "\r")  # Clear line
