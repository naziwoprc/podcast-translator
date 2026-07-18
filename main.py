import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

podcast_chunks = [
    {'start': '00:00', 'end': '06:25', 'text': 'Metallica - Nothing Else Matters (Traduction francaise)'},
    {'start': '00:00', 'end': '02:47', 'text': 'System of a down - Lonely day (lyrics)'}
]

df = pd.DataFrame(podcast_chunks)

# api handling part
API_KEY = os.getenv("NVIDIA_API_KEY")

URL = "https://integrate.api.nvidia.com/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def translate_with_nvidia (english_text):
    prompt = f"Translate this podcast line to fluent and natural Persian (Farsi). Only return the translation, nothing else: {english_text}"
    
    payload = {
        'model': 'meta/llama-3.1-70b-instruct',
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.2,
        'max_tokens': 1024
    }

  
    response = requests.post(URL, headers=headers, json=payload)
    
  
    if response.status_code == 200:
        result_json = response.json()
        return result_json["choices"][0]["message"]["content"].strip()
    else:
        return f"Error: {response.status_code} - {response.text}"

df['translation'] = df['text'].apply(translate_with_nvidia)

print("--- جدول نهایی با فیلتر شرطی ---")
print(df)