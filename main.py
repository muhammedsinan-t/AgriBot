"""
Main entry point for the AgriBot application.
"""

from chatbot.ui import print_banner, print_help_menu, print_bot_message, print_loading
from chatbot.processor import clean_input
from chatbot.matcher import get_response
import sys
import io

# Force UTF-8 encoding for standard output to support emojis on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def main():
    # Show welcome banner and initial instructions
    print_banner()
    print_bot_message("Hello there! I am AgriBot. I can help you with your agriculture-related questions.")
    print_help_menu()

    while True:
        try:
            # Get user input
            print() # Add a small spacing
            user_input = input("🌾 You: ").strip()

            # Exit condition
            if user_input.lower() in ['exit', 'quit']:
                print_bot_message("Goodbye! Happy farming! 🌾🚜")
                break
                
            # If empty input, simply continue
            if not user_input:
                continue

            # Process input
            cleaned_text = clean_input(user_input)
            
            # Show a simple loading effect
            print_loading()

            # Get the appropriate response
            response = get_response(cleaned_text)

            # Output response
            print_bot_message(response)

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print()
            print_bot_message("Goodbye! Happy farming! 🌾🚜")
            break
        except Exception as e:
            print_bot_message("Oops, something went wrong. Let's try again.")

if __name__ == "__main__":
    main()