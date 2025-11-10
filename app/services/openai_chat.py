from openai import OpenAI
from app.config import settings

# Initialize OpenAI client with API key from your .env
client = OpenAI(api_key=settings.OPENAI_API_KEY)

def get_response(message: str, topic: str = "General", context: list = None) -> str:
    """
    Generate a chat response from OpenAI GPT model.

    Args:
        message (str): The latest user message.
        topic (str): Context or category of the conversation.
        context (list): Previous messages [{'message': str, 'response': str}, ...]

    Returns:
        str: Model's response text or error message.
    """
    # Start with a system prompt
    messages = [{"role": "system", "content": f"You are an AI assistant that helps users about {topic}."}]

    # Add chat history (if any)
    if context:
        for entry in context[-5:]:  # limit to last 5 exchanges for brevity
            messages.append({"role": "user", "content": entry["message"]})
            messages.append({"role": "assistant", "content": entry["response"]})

    # Add the latest user message
    messages.append({"role": "user", "content": message})

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            temperature=0.7,
            max_tokens=500,
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"⚠️ Error communicating with OpenAI: {e}"
