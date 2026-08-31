"""
AI Agent module: A simple chat assistant that answers questions about using the app.

Uses Groq if GROQ_API_KEY is set in the environment; otherwise falls
back to a small deterministic responder so the app works with zero
API keys.
"""
import os

SYSTEM_PROMPT = (
    "You are a helpful assistant embedded in this web app. "
    "A simple chat assistant that answers questions about using the app. Keep answers short and friendly."
)


def _groq_available():
    return bool(os.environ.get("GROQ_API_KEY"))


def _rule_based_response(message: str) -> str:
    text = message.lower()
    if "help" in text or "how" in text:
        return "You can add items on the Items page, or ask me anything here."
    if "hello" in text or "hi" in text:
        return "Hello! How can I help you with this app today?"
    return "Thanks for your message! (Connect GROQ_API_KEY for smarter replies.)"


def respond(message: str) -> str:
    if _groq_available():
        try:
            from groq import Groq
            client = Groq(api_key=os.environ["GROQ_API_KEY"])
            model = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b")
            resp = client.chat.completions.create(
                model=model,
                max_tokens=300,
                temperature=0.4,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": message},
                ],
            )
            return resp.choices[0].message.content or _rule_based_response(message)
        except Exception:
            return _rule_based_response(message)
    return _rule_based_response(message)
