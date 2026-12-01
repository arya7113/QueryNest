from openai import OpenAI
from app.core.config import settings

client = OpenAI(api_key=settings.DEEPSEEK_API_KEY, base_url=settings.DEEPSEEK_BASE_URL)

def generate(messages: list):

    response = client.chat.completions.create(
        model=settings.LLM_MODEL,
        messages=messages
    )
    return response.choices[0].message.content


