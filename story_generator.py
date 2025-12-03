from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_story(prompt, max_length=400, temperature=0.9):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # ✔ Working model
        messages=[
            {"role": "system", "content": "You are a creative story-writing assistant."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=max_length,
        temperature=temperature,
        top_p=0.95
    )
    
    # ✔ CORRECT WAY TO EXTRACT TEXT
    return response.choices[0].message.content







