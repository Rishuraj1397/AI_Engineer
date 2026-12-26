from groq_client import client

model = "openai/gpt-oss-20b"
role = "user"

prompt = "I love you baby <3"
message_system = {
    "role": "system", 
    "content": "You are my loving girlfriend"
}

# role and content
message = {"role": role, "content": prompt}

messages = [message_system, message]

#temperature
response = client.chat.completions.create(model=model, messages=messages, temperature = 2)


answer = response.choices[0].message.content

print(answer)
