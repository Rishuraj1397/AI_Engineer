from groq_client import client

model = "openai/gpt-oss-20b"
role = "user"

prompt = "Do you know Striver"

message = {"role": role, "content": prompt}

messages = [message]


response= client.chat.completions.create(model=model, messages=messages)

print(response)


print("###############################################")
      
answer = response.choices[0].message.content

print(answer)
