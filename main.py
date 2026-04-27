"""
Mental Health Support Chatbot
INT428 - Foundations & Applications of AI
Domain-Specific Generative AI Chatbot Using APIs

Entry Point: Run this file to start the chatbot.
Usage: python main.py
"""

from chatbot import MentalHealthChatbot
from ui import ChatUI


def main():
    print("=" * 60)
    print("   🧠 Mental Health Support Chatbot")
    print("   INT428 - AI Project | Domain: Healthcare / Wellness")
    print("=" * 60)
    print()

    # Initialize chatbot with domain configuration
    bot = MentalHealthChatbot()

    # Launch CLI-based UI
    ui = ChatUI(bot)
    ui.run()


if __name__ == "__main__":
    main()
