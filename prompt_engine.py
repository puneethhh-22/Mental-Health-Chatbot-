"""
prompt_engine.py
----------------
Prompt Engineering module for Mental Health Chatbot.

Covers syllabus topics:
- Unit V: Prompt Engineering - fundamentals, key elements, prompt patterns
- Unit V: Prompt Tuning - adjusting prompts for domain control
- Unit IV: NLP - Tokenization, context management
- Unit IV: Attention mechanism (few-shot examples act as attention guides)
"""

from config import DomainConfig


class PromptEngine:
    """
    Constructs well-structured prompts for the LLM.

    Prompt Architecture (Unit V - Key elements of a good prompt):
    ┌─────────────────────────────────────────┐
    │  1. SYSTEM PROMPT (Role + Constraints)  │
    │  2. FEW-SHOT EXAMPLES (Optional)        │
    │  3. CONVERSATION HISTORY               │
    │  4. CURRENT USER MESSAGE               │
    └─────────────────────────────────────────┘

    Prompt Patterns Used:
    - Role Pattern: "You are a compassionate mental health assistant..."
    - Constraint Pattern: Domain boundaries and safety rules
    - Chain-of-Thought: Multi-step reasoning for complex emotional support
    - Few-shot: Example Q&A pairs to guide response style
    """

    def __init__(self, domain: DomainConfig):
        self.domain = domain
        self.few_shot_examples = self._load_few_shot_examples()

    def build_messages(self, user_message: str, history: list) -> list:
        """
        Build the complete message list for the LLM API call.

        Format (OpenAI Chat Completions format):
        [
            {"role": "system", "content": <system_prompt>},
            {"role": "user",   "content": <example_q>},    # few-shot
            {"role": "assistant", "content": <example_a>}, # few-shot
            ... (conversation history) ...
            {"role": "user",   "content": <current_message>}
        ]

        Args:
            user_message: Current user input
            history: List of (user_msg, bot_msg) tuples from memory

        Returns:
            List of message dicts ready for API call
        """
        messages = []

        # 1. System Prompt (Role + Constraints + Style)
        messages.append({
            "role": "system",
            "content": self.domain.system_prompt
        })

        # 2. Few-Shot Examples (Prompt Tuning - Unit V)
        # Helps model learn domain-appropriate response style
        for example in self.few_shot_examples:
            messages.append({"role": "user",      "content": example["user"]})
            messages.append({"role": "assistant", "content": example["assistant"]})

        # 3. Conversation History (Context Window Management - Unit IV)
        for user_turn, bot_turn in history:
            messages.append({"role": "user",      "content": user_turn})
            messages.append({"role": "assistant", "content": bot_turn})

        # 4. Current User Message
        messages.append({"role": "user", "content": user_message})

        return messages

    def _load_few_shot_examples(self) -> list:
        """
        Few-shot examples for prompt tuning.

        These teach the model:
        - Domain-appropriate tone (empathetic, not clinical)
        - Response length (concise, 3-5 sentences)
        - Safety boundary (redirect to professionals when needed)

        Source: Adapted from CBT guidelines and NIMHANS psychoeducation materials.
        """
        return [
            {
                "user": "I've been feeling really anxious lately and can't stop worrying.",
                "assistant": (
                    "I hear you, and I want you to know that feeling anxious is something many people experience. "
                    "Anxiety often makes our mind race with 'what if' thoughts that feel very real but may not reflect reality. "
                    "One thing that can help right now is a simple breathing exercise — try inhaling for 4 counts, "
                    "holding for 4, and exhaling for 6. Would you like to try that together, or would you rather talk about what's been worrying you?"
                )
            },
            {
                "user": "I feel like no one understands me and I'm always alone.",
                "assistant": (
                    "That feeling of loneliness and being misunderstood is really painful, and I'm glad you're sharing it with me. "
                    "You're not alone in feeling this way — many people go through periods where connection feels out of reach. "
                    "Sometimes it helps to start small: one honest conversation with someone you trust, or even journaling your thoughts. "
                    "Would you like to explore what makes it hard to feel understood by people around you?"
                )
            },
            {
                "user": "I can't sleep at night. My mind just won't stop.",
                "assistant": (
                    "Racing thoughts at night are incredibly frustrating and can drain your energy for the next day. "
                    "This is very common, especially when we're stressed or anxious. "
                    "A technique called 'cognitive offloading' can help — try writing down everything on your mind before bed to get it out of your head. "
                    "If sleep issues persist for more than 2 weeks, it's a good idea to speak with a doctor. "
                    "Would you like some more sleep hygiene tips?"
                )
            }
        ]

    def build_mood_check_prompt(self, mood_score: int) -> str:
        """
        Generate a mood-responsive prompt based on user's mood score (1-10).
        Used by the mood tracking feature.

        Args:
            mood_score: Integer 1-10 (1=very low, 10=very happy)

        Returns:
            Tailored follow-up question string
        """
        if mood_score <= 3:
            return (
                f"The user rated their mood as {mood_score}/10 (very low). "
                "Respond with deep empathy, validate their feelings, and gently explore what's bringing them down. "
                "Do NOT immediately suggest solutions. Listen first."
            )
        elif mood_score <= 6:
            return (
                f"The user rated their mood as {mood_score}/10 (moderate). "
                "Acknowledge their state, ask what's been on their mind, and offer one small coping strategy."
            )
        else:
            return (
                f"The user rated their mood as {mood_score}/10 (good). "
                "Celebrate their positive state, ask what's been going well, and reinforce healthy habits."
            )
