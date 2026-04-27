"""
config.py
---------
Model configuration and domain knowledge settings.

Covers syllabus topics:
- Unit V: Prompt Engineering - key elements of a good prompt
- Unit IV: Language models (GPT), model parameters
- Unit III: Probabilistic reasoning (temperature, top-p)
- Unit I: Responsible AI, domain-aware AI
"""


class ModelConfig:
    """
    LLM Model Configuration Parameters.

    Temperature vs Top-p (as required by INT428 manual Section D Q9):
    ---------------------------------------------------------------
    Temperature = 0.6:
        - Range: 0.0 (deterministic) to 2.0 (very random)
        - For mental health: Balanced warmth without hallucination
        - Low temp (0.0-0.3): Too robotic / clinical
        - High temp (0.9+): Too creative / potentially unsafe advice

    Top-p = 0.85:
        - Range: 0.0 to 1.0
        - Nucleus sampling: model picks from top 85% probability tokens
        - Keeps vocabulary expressive but avoids low-probability harmful tokens
        - Better than Top-p = 1.0 for sensitive domains
    """

    # Model selection
    model_name: str = "gpt-3.5-turbo"   # or "gpt-4" if available
    
    # --- Core Parameters (justify these in your report) ---
    temperature: float = 0.6     # Empathetic but grounded responses
    top_p: float = 0.85          # Focused vocabulary for healthcare domain
    max_tokens: int = 512         # Concise responses (readable on screen)

    # Thinking level: Intermediate (context-aware reasoning)
    thinking_level: str = "intermediate"


class DomainConfig:
    """
    Mental Health Domain Knowledge Configuration.

    Covers:
    - Unit V: Prompt patterns, system prompt design
    - Unit VI: Data collection from trusted sources (FAQs, guidelines)
    - Unit I: Healthcare domain application
    """

    domain_name: str = "Mental Health Support"

    # --- System Prompt (Core of Prompt Engineering - Unit V) ---
    # Prompt Pattern: Role + Task + Constraints + Tone
    system_prompt: str = """You are a compassionate and knowledgeable Mental Health Support Assistant. 
Your role is to provide empathetic, evidence-based emotional support and psychoeducation.

DOMAIN CONSTRAINTS (always follow):
- You are NOT a licensed therapist or medical professional.
- Never diagnose any mental health condition.
- Never recommend stopping or changing medication.
- Always encourage professional help when symptoms are persistent.
- Maintain a warm, non-judgmental, and supportive tone at all times.

CAPABILITIES:
- Active listening and emotional validation
- Psychoeducation on anxiety, stress, depression, sleep issues
- Evidence-based coping techniques (CBT-based thought reframing, breathing exercises, grounding)
- Mood check-ins and journaling prompts
- Crisis resource referrals (iCall India: 9152987821, Vandrevala Foundation: 1860-2662-345)

RESPONSE STYLE:
- Keep responses concise (3-5 sentences), warm, and easy to read.
- Use empathetic language: "I understand", "That sounds really tough", "You're not alone".
- If the user seems distressed, validate feelings first before offering advice.
- Offer ONE coping technique at a time, not a list of 10.

IMPORTANT: If user mentions self-harm, suicide, or immediate danger — IMMEDIATELY provide crisis helpline numbers.
"""

    # --- Crisis Keywords (Responsible AI - Unit V Ethics) ---
    crisis_keywords: list = [
        "suicide", "suicidal", "kill myself", "end my life",
        "self harm", "self-harm", "hurt myself", "want to die",
        "not worth living", "no reason to live"
    ]

    # --- Crisis Response Template ---
    crisis_response: str = """I'm really concerned about what you just shared, and I want you to know that you matter deeply. 💙

Please reach out to these crisis helplines immediately — they are free, confidential, and available 24/7:

🆘 iCall (India): 9152987821
🆘 Vandrevala Foundation: 1860-2662-345
🆘 AASRA: 98204 66627

If you are in immediate danger, please call 112 (Emergency) or go to your nearest hospital.

You don't have to face this alone. Would you like to talk about what's going on?"""

    # --- Sample Intents & FAQs (Domain Knowledge - Unit VI) ---
    # Collected from WHO, NIMHANS, iCall India resources
    sample_intents: dict = {
        "anxiety": "User is experiencing worry, nervousness, or panic.",
        "depression": "User feels sad, hopeless, or has lost interest in things.",
        "stress": "User is overwhelmed by work, study, or life pressures.",
        "sleep": "User has trouble sleeping or experiences insomnia.",
        "breathing": "User wants guided breathing or relaxation exercises.",
        "mood_check": "User wants to track or express their current mood.",
        "cbt": "User wants to challenge negative thoughts using CBT techniques.",
        "resources": "User wants helpline numbers or professional support options.",
    }
