from groq_client import client

model = "openai/gpt-oss-20b"
role = "user"


# 3 Prompts

prompt1 = "Hi!"
prompt2 = "Explain time travel in detail"
prompt3 = "write a 1000 words essay on machiine learning"

prompts=[prompt1, prompt2, prompt3]
for prompt in prompts:
    message = {
        "role" : role,
        "content" : prompt
    }
    messages = [message]

    response=client.chat.completions.create(model=model, messages= messages, max_tokens = 50)
    usage = response.usage
    print(f"Prompt: {prompt} --> your tokens: {usage.prompt_tokens} completion tokens: {usage.completion_tokens} total tokens: {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")