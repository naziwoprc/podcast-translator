# import os
# from dotenv import load_dotenv
# import requests

# load_dotenv()

# API_KEY = os.getenv("NVIDIA_API_KEY")

# URL = "https://integrate.api.nvidia.com/v1/chat/completions"

# headers = {
#     "Authorization": f"Bearer {API_KEY}",
#     "Content-Type": "application/json"
# }


# def translate_with_nvidia(english_text):
#     prompt = f"Translate this podcast line to fluent and natural Persian (Farsi). Only return the translation, nothing else: {english_text}"
    
#     payload = {
#         "model": "meta/llama-3.1-70b-instruct",
#         "messages": [{"role": "user", "content": prompt}],
#         "temperature": 0.2,
#         "max_tokens": 1024
#     }

   
#     response = requests.post(URL, headers=headers, json=payload)
    
   
#     if response.status_code == 200:
#         result_json = response.json()
#         return result_json["choices"][0]["message"]["content"].strip()
#     else:
#         return f"Error: {response.status_code} - {response.text}"


# sample_text = "System of a down - Lonely day (lyrics)"
# print("در حال ترجمه با انویدیا...")
# print(translate_with_nvidia(sample_text))


#-----------------------------------------------------------------
sample_seconds = 3661.789
def format_timestamp(sec):
    hours = int(sec // 3600)
    minutes = int((sec % 3600) // 60)
    seconds_time = int(sec % 60)
    milliseconds = int((sec - int(sec)) * 1000)
    return f"{hours:02}:{minutes:02}:{seconds_time:02},{milliseconds:03}"

print(format_timestamp(sample_seconds))  # Output: 01:01:01,789
