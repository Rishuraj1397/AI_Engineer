from groq_client import client

model = "openai/gpt-oss-20b"
role = "user"

#Structured
from pydantic import BaseModel

class Ticket(BaseModel):
    name:str
    email:str
    issue: str
    num: int


schema= Ticket.model_json_schema()

response_format = {
    "type": "json_object"
}

system_prompt =  f"""
Extract the personal information  from the ticket strictly based on the given schema.And give me a json output.
{schema}
"""


message_system = {
    "role" : "system",
    "content" : system_prompt
}



text = "Hello my name is rishu raj. I purchased buggati last morning from amazon now it stopped working and i want to refund it from flipkart. My contact no is 42566 and my email is rishuraj1397@gmail.com. Please contact me asap"

prompt = f"""
This is a customer ticket. Please extract useful information from it.{text}
"""
message = {
    "role" : role,
    "content" : prompt
}

messages = [message_system,message]

response = client.chat.completions.create(model = model , messages = messages, response_format= response_format)

answer = response.choices[0].message.content
print(answer)