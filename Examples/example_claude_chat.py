import asyncio
import dotenv
dotenv.load_dotenv()

from auto_sap.classes.chat_classes import ClaudeChat, ClaudeChatAsync

# --- Sync example ---
chat_bot = ClaudeChat(model_name="claude-haiku-4-5-20251001")

response = chat_bot.get_response("What is the capital of France? Be concise.")
print(response["content"])

# --- Async example ---
async def main():
    async_bot = ClaudeChatAsync(model_name="claude-haiku-4-5-20251001")

    prompts = [
        "What is the capital of France? one word.",
        "What is the capital of Germany? one word.",
        "What is the capital of Japan? one word.",
    ]

    responses = await asyncio.gather(*[async_bot.get_response(p) for p in prompts])

    for prompt, response in zip(prompts, responses):
        print(f"Q: {prompt}")
        print(f"A: {response['content']}\n")

asyncio.run(main())
