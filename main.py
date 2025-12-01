import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

APIKey = os.getenv("ApiKey")

client = Groq(api_key=APIKey)

system_prompt = {
    "role": "system",
    "content":
    "You are a helpful assistant. Give me detailed answers when i ask a question."
}

chat_history = [system_prompt]

while True:
  user_input = input("Question: ")

  chat_history.append({"role": "user", "content": user_input})

  response = client.chat.completions.create(model="llama-3.3-70b-versatile",
                                            messages=chat_history,
                                            max_tokens=500,
                                            temperature=1.2)

  chat_history.append({
      "role": "assistant",
      "content": response.choices[0].message.content
  })

  print("Answer:", response.choices[0].message.content)
