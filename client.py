from openai import openAi
client = openAi(
# ✅ Paste your actual OpenAI API key here (do not share this key publicly!)
 api_key = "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",
)
response = client.chat.completions.create(
    model="gpt-3.5-turbo",  # or "gpt-4" if you have access
    messages=[
        {"role": "system", "content": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa and Google Assistant."},
        {"role": "user", "content": "what is coding"}
    ]
)

print(response.choices[0].message.content)
