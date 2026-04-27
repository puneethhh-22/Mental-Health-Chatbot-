"""
ui.py
-----
Command-Line Interface for the Mental Health Support Chatbot.

Covers syllabus topics:
- Unit I: Applications of AI (interactive AI system)
- Unit V: Responsible AI (crisis handling, ethical interaction)
- Unit IV: Digital assistants UX patterns
"""

from chatbot import MentalHealthChatbot


class ChatUI:
    """
    Terminal-based Chat Interface.

    Features:
    - Color-coded output for bot vs user
    - Mood check-in feature
    - Journaling prompt
    - Session summary on exit
    - Special commands: /help, /mood, /journal, /reset, /quit
    """

    # ANSI Color codes for terminal styling
    COLORS = {
        "bot":     "\033[94m",   # Blue  → Bot messages
        "user":    "\033[92m",   # Green → User messages
        "system":  "\033[93m",   # Yellow → System messages
        "error":   "\033[91m",   # Red → Errors
        "reset":   "\033[0m",    # Reset color
        "bold":    "\033[1m",
    }

    COMMANDS = {
        "/help":    "Show all available commands",
        "/mood":    "Log your current mood (1-10 scale)",
        "/journal": "Get a journaling prompt to reflect on your feelings",
        "/reset":   "Clear conversation history and start fresh",
        "/summary": "See your session summary and mood trend",
        "/quit":    "Exit the chatbot",
    }

    JOURNAL_PROMPTS = [
        "What's one thing that made you feel something strongly today?",
        "Describe your current emotional state in 3 words. What caused it?",
        "What's been weighing on your mind lately? Write freely for 5 minutes.",
        "What's one thing you're grateful for today, even if small?",
        "If your emotions right now were weather, what would the forecast be?",
        "Write about a moment today where you felt at peace, even briefly.",
        "What would you say to a friend going through what you're experiencing?",
    ]

    def __init__(self, bot: MentalHealthChatbot):
        self.bot = bot
        self._journal_index = 0

    def run(self) -> None:
        """Main interaction loop."""
        self._print_welcome()

        while True:
            try:
                user_input = input(
                    f"{self.COLORS['user']}You: {self.COLORS['reset']}"
                ).strip()

                if not user_input:
                    continue

                # Handle special commands
                if user_input.startswith("/"):
                    should_continue = self._handle_command(user_input.lower())
                    if not should_continue:
                        break
                    continue

                # Regular chat message
                print(f"{self.COLORS['system']}[Thinking...]{self.COLORS['reset']}")
                response = self.bot.chat(user_input)
                print(f"\n{self.COLORS['bot']}🤖 MindBot: {self.COLORS['reset']}{response}\n")

            except KeyboardInterrupt:
                print("\n")
                self._print_goodbye()
                break

    def _handle_command(self, command: str) -> bool:
        """
        Process a special command.

        Returns:
            True to continue the loop, False to exit
        """
        if command == "/quit":
            self._print_goodbye()
            return False

        elif command == "/help":
            self._print_help()

        elif command == "/mood":
            self._mood_checkin()

        elif command == "/journal":
            self._journal_prompt()

        elif command == "/reset":
            self.bot.reset_memory()
            self._print_system("Memory cleared! Starting fresh conversation. 🌱")

        elif command == "/summary":
            self._print_summary()

        else:
            self._print_system(f"Unknown command: '{command}'. Type /help for available commands.")

        return True

    def _mood_checkin(self) -> None:
        """Interactive mood check-in (1-10 scale)."""
        self._print_system("📊 Mood Check-In")
        print("  Rate your current mood from 1 to 10:")
        print("  1 = Very low / struggling badly")
        print("  5 = Okay / neutral")
        print(" 10 = Great / feeling good\n")

        try:
            score_input = input("  Your mood score: ").strip()
            score = int(score_input)

            if not 1 <= score <= 10:
                self._print_system("Please enter a number between 1 and 10.")
                return

            note = input("  Optional — what's contributing to this mood? (or press Enter to skip): ").strip()

            # Log mood to memory
            self.bot.memory.log_mood(score, note)

            # Get mood-responsive message from chatbot
            from prompt_engine import PromptEngine
            mood_context = self.bot.prompt_engine.build_mood_check_prompt(score)
            full_prompt = f"[Mood score: {score}/10] {note if note else 'No additional note.'}"

            response = self.bot.chat(full_prompt)
            print(f"\n{self.COLORS['bot']}🤖 MindBot: {self.COLORS['reset']}{response}\n")

        except ValueError:
            self._print_system("Invalid input. Please enter a number between 1 and 10.")

    def _journal_prompt(self) -> None:
        """Display a rotating journaling prompt."""
        prompt = self.JOURNAL_PROMPTS[self._journal_index % len(self.JOURNAL_PROMPTS)]
        self._journal_index += 1

        self._print_system("📔 Journaling Prompt")
        print(f"\n  ✍️  {prompt}\n")
        print("  Take your time. You can share what you write here, or keep it private.\n")

    def _print_summary(self) -> None:
        """Display session statistics and mood trend."""
        summary = self.bot.get_session_summary()
        mood_avg = self.bot.memory.get_mood_average()
        mood_log = self.bot.memory.get_mood_trend()

        self._print_system("📋 Session Summary")
        print(f"  🔄 Total conversation turns : {summary['total_turns']}")
        print(f"  🤖 Model used               : {summary['model']}")
        print(f"  🌡️  Temperature               : {summary['temperature']}")
        print(f"  📊 Top-p                     : {summary['top_p']}")

        if mood_log:
            print(f"\n  Mood Log ({len(mood_log)} entries):")
            for i, entry in enumerate(mood_log, 1):
                bar = "█" * entry["score"] + "░" * (10 - entry["score"])
                print(f"    [{i}] {entry['time']} | {bar} {entry['score']}/10 | {entry['note'] or '-'}")
            print(f"\n  Average mood this session: {mood_avg}/10")
        else:
            print("\n  No mood entries this session. Try /mood to log your mood!")
        print()

    def _print_welcome(self) -> None:
        """Display welcome banner."""
        print(f"{self.COLORS['bot']}")
        print("┌─────────────────────────────────────────────────────┐")
        print("│          🧠  MindBot - Mental Health Support         │")
        print("│                                                     │")
        print("│  Hi! I'm MindBot. I'm here to listen, support,     │")
        print("│  and share evidence-based coping strategies.        │")
        print("│                                                     │")
        print("│  ⚠️  I am NOT a licensed therapist. For serious      │")
        print("│     mental health concerns, please see a doctor.    │")
        print("│                                                     │")
        print("│  Type /help to see available commands.              │")
        print("└─────────────────────────────────────────────────────┘")
        print(f"{self.COLORS['reset']}")
        print(f"{self.COLORS['bot']}🤖 MindBot: {self.COLORS['reset']}Hello! I'm so glad you're here. 💙")
        print("How are you feeling today? You can tell me anything — this is a safe space.\n")

    def _print_goodbye(self) -> None:
        """Display exit message."""
        self._print_summary()
        print(f"{self.COLORS['bot']}🤖 MindBot: {self.COLORS['reset']}")
        print("  Take care of yourself. Remember, reaching out for help is a sign of strength.")
        print("  If you ever need immediate support:")
        print("  🆘 iCall India: 9152987821 | Vandrevala: 1860-2662-345\n")

    def _print_help(self) -> None:
        """Display help menu."""
        self._print_system("Available Commands")
        for cmd, desc in self.COMMANDS.items():
            print(f"  {self.COLORS['bold']}{cmd:<12}{self.COLORS['reset']} — {desc}")
        print()

    def _print_system(self, message: str) -> None:
        """Print a system-level message."""
        print(f"\n{self.COLORS['system']}[System] {message}{self.COLORS['reset']}\n")
