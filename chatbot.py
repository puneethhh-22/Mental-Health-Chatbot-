"""
chatbot.py
----------
Core chatbot engine for Mental Health Support Bot.

Covers syllabus topics:
- Unit IV: Building chatbots and digital assistants
- Unit IV: NLP, Tokenization, Embeddings, Language Models (GPT)
- Unit V: Prompt Engineering - System prompts, prompt patterns, prompt tuning
- Unit III: Probabilistic reasoning (temperature / top-p configuration)
- Unit I: Applications in healthcare domain
"""

import os
from config import ModelConfig, DomainConfig
from memory import ConversationMemory
from prompt_engine import PromptEngine


class MentalHealthChatbot:
    """
    Domain-Specific Generative AI Chatbot for Mental Health Support.

    Architecture:
        User Input → Prompt Engine → LLM API → Response Filter → Output

    Model Configuration:
        - Temperature: 0.6 (balanced: empathetic but not random)
        - Top-p: 0.85 (focused but expressive vocabulary)
        - Max tokens: 512 (concise, readable responses)
    """

    def __init__(self):
        self.config = ModelConfig()
        self.domain = DomainConfig()
        self.memory = ConversationMemory(max_turns=10)
        self.prompt_engine = PromptEngine(self.domain)
        self.client = self._initialize_client()
        print(f"[Chatbot] Initialized | Model: {self.config.model_name}")
        print(f"[Chatbot] Temperature: {self.config.temperature} | Top-p: {self.config.top_p}")

    def _initialize_client(self):
        """Initialize the OpenAI-compatible API client."""
        try:
            from openai import OpenAI
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise EnvironmentError(
                    "OPENAI_API_KEY not set. Please set it in your environment:\n"
                    "  Windows: set OPENAI_API_KEY=your_key_here\n"
                    "  Mac/Linux: export OPENAI_API_KEY=your_key_here"
                )
            return OpenAI(api_key=api_key)
        except ImportError:
            raise ImportError(
                "OpenAI package not installed. Run: pip install openai"
            )

    def chat(self, user_message: str) -> str:
        """
        Process user message and return chatbot response.

        Steps:
        1. Detect crisis keywords (safety first)
        2. Build prompt with conversation history
        3. Call LLM API with domain-tuned parameters
        4. Store in memory and return response

        Args:
            user_message: Raw user input text

        Returns:
            Chatbot response string
        """
        # Step 1: Crisis detection (responsible AI - Unit V)
        if self._is_crisis(user_message):
            return self.domain.crisis_response

        # Step 2: Build prompt using Prompt Engineering (Unit V)
        messages = self.prompt_engine.build_messages(
            user_message=user_message,
            history=self.memory.get_history()
        )

        # Step 3: LLM API call with model configuration (Unit IV)
        try:
            response = self.client.chat.completions.create(
                model=self.config.model_name,
                messages=messages,
                temperature=self.config.temperature,   # Controls randomness
                top_p=self.config.top_p,               # Nucleus sampling
                max_tokens=self.config.max_tokens,
                presence_penalty=0.3,   # Reduce repetition
                frequency_penalty=0.2,
            )
            bot_reply = response.choices[0].message.content.strip()

        except Exception as e:
            bot_reply = f"I'm having trouble connecting right now. Please try again. ({str(e)})"

        # Step 4: Store turn in conversation memory (Unit IV - context window)
        self.memory.add_turn(user_message, bot_reply)

        return bot_reply

    def _is_crisis(self, text: str) -> bool:
        """
        Detect crisis keywords in user input.
        Responsible AI implementation (Unit V: Ethics & Responsible AI).
        """
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.domain.crisis_keywords)

    def reset_memory(self):
        """Clear conversation history and start fresh session."""
        self.memory.clear()
        print("[Chatbot] Memory cleared. Starting new session.")

    def get_session_summary(self) -> dict:
        """Return session statistics for debugging/evaluation."""
        return {
            "total_turns": self.memory.turn_count,
            "model": self.config.model_name,
            "temperature": self.config.temperature,
            "top_p": self.config.top_p,
        }
