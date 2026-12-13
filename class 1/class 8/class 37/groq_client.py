import config
from openai import OpenAI

GROQ_URL = "https://api.groq.com/openai/v1"
MODELS = getattr(
    config,
    "GROQ_MODELS",
    ["meta-llama/Llama-3-8B-Instruct",
     "Qwen/Qwen2.5-7B-Instruct",
     "deepseek-ai/DeepSeek-V3",
     "openai/gpt-oss-120b",
     "MiniMaxAI/MiniMax-M1-80k"]
)


def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "GROQ_API_KEY", None)
    if not key:
        return "Error: GROQ_API_KEY missing in config.py"

    client = OpenAI(api_key=key, base_url=GROQ_URL)
    errors = []

    for model in MODELS:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            errors.append(f"{model}: {type(e).__name__}: {e}")

    return (
        "Groq models failed.\n"
        f"Tried models: {MODELS}\n"
        "Details:\n" + "\n".join(errors)
    )