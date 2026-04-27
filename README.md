# 🧠 MindBot — Mental Health Support Chatbot
### INT428 — Foundations & Applications of AI | Domain: Healthcare / Wellness

---

## 📁 Project Structure

```
mental_health_bot/
│
├── main.py             → Entry point (run this to start CLI chatbot)
├── chatbot.py          → Core chatbot engine + API integration
├── config.py           → Model config (temperature, top-p) + domain settings
├── prompt_engine.py    → Prompt Engineering module (system prompt, few-shot)
├── memory.py           → Conversation memory + mood tracking
├── ui.py               → CLI User Interface with commands
├── streamlit_app.py    → Web UI (optional, run with streamlit)
├── requirements.txt    → Python dependencies
└── README.md           → This file
```

---

## 🔧 Setup Instructions

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set Your API Key
**Windows:**
```bash
set OPENAI_API_KEY=your_openai_api_key_here
```
**Mac/Linux:**
```bash
export OPENAI_API_KEY=your_openai_api_key_here
```

### Step 3: Run the Chatbot

**CLI Mode (Terminal):**
```bash
python main.py
```

**Web UI Mode (Streamlit):**
```bash
streamlit run streamlit_app.py
```

---

## 💬 CLI Commands

| Command    | Description                          |
|------------|--------------------------------------|
| `/help`    | Show all available commands          |
| `/mood`    | Log your current mood (1-10)         |
| `/journal` | Get a journaling prompt              |
| `/reset`   | Clear conversation history           |
| `/summary` | View session stats and mood trend    |
| `/quit`    | Exit the chatbot                     |

---

## 🎓 Syllabus Coverage Map (INT428)

| Unit | Topic | Implemented In |
|------|-------|---------------|
| Unit I | AI in Healthcare domain | `config.py`, `chatbot.py` |
| Unit I | Responsible AI | `config.py` (crisis detection) |
| Unit III | Probabilistic reasoning | `config.py` (temperature, top-p) |
| Unit IV | NLP, Language Models (GPT) | `chatbot.py`, `prompt_engine.py` |
| Unit IV | Building chatbots | Entire project |
| Unit IV | Context window, Attention | `memory.py`, `prompt_engine.py` |
| Unit V | Prompt Engineering | `prompt_engine.py` |
| Unit V | Prompt Patterns | Few-shot examples in `prompt_engine.py` |
| Unit V | Generative AI, LLMs | OpenAI GPT API in `chatbot.py` |
| Unit V | Ethics & Responsible AI | Crisis detection, disclaimers |
| Unit VI | AI Tools & Frameworks | Streamlit in `streamlit_app.py` |

---

## ⚙️ Model Configuration Justification

| Parameter | Value | Reason |
|-----------|-------|--------|
| Temperature | 0.6 | Empathetic but factual — avoids hallucination in health domain |
| Top-p | 0.85 | Expressive vocabulary without low-probability harmful tokens |
| Max Tokens | 512 | Concise, readable responses (3-5 sentences) |
| Model | gpt-3.5-turbo | Cost-effective, strong language understanding |

---

## 🆘 Crisis Helplines (India)
- **iCall**: 9152987821
- **Vandrevala Foundation**: 1860-2662-345
- **AASRA**: 98204 66627
- **Emergency**: 112

---

## ⚠️ Disclaimer
MindBot is an AI-based educational project. It is NOT a substitute for professional mental health care.
Always consult a qualified mental health professional for clinical advice.
