import os

import requests
import pandas as pd
from dotenv import load_dotenv
import whisper
import yt_dlp

load_dotenv()

FFMPEG_PATH = os.getenv("FFMPEG_PATH")
if FFMPEG_PATH:
    os.environ["PATH"] += os.path.pathsep + FFMPEG_PATH

# taking the audio from the source
def download_audio(youtube_url):
    print('--- start download audio \n')
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'podcast_audio.%(ext)s',
        'nocheckcertificate': True,
        'ffmpeg_location': FFMPEG_PATH,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192'
        }],
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_url])
    print('--- end download audio \n')
    return 'podcast_audio.mp3'

def transcribe_audio(audio_file):
    print('--- start transcribe audio \n')
    model = whisper.load_model('base')
    result = model.transcribe(audio_file)

    chunks = []
    for segment in result['segments']:
        
        start_min = int(segment['start'] // 60)
        start_sec = int(segment['start'] % 60)
        start_time = f"{start_min:02d}:{start_sec:02d}"

        chunks.append({
            'start': start_time,
            'text': segment['text'].strip()
        })
    return chunks

# translation with the help of llama model
API_KEY = os.getenv("NVIDIA_API_KEY")
URL = "https://integrate.api.nvidia.com/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}    

def translate_bulk(english_lines):
    print(f'--- Sending {len(english_lines)} lines to Llama at once... \n')
    
    
    prompt = (
        "You are a fluent Persian translator. Translate the following podcast/lyrics lines into natural Persian. "
        "Keep the exact same number of lines. Do not add explanations. "
        "Here is the text:\n" + "\n".join(english_lines)
    )

    payload = {
        'model': 'meta/llama-3.1-70b-instruct',
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.2,
        'max_tokens': 4000  
    }
    
    try:
        response = requests.post(URL, headers=headers, json=payload)
        if response.status_code == 200:
            result_json = response.json()
            translated_text = result_json['choices'][0]['message']['content'].strip()
            
            return translated_text.split('\n')
        else:
            print(f"API Error: {response.status_code}")
            return [f"Error: {response.status_code}"] * len(english_lines)
    except Exception as e:
        return ["Connection Error"] * len(english_lines)
    
def get_output_filename():
            filename = input("Enter the name of the CSV file to save (e.g., translated_podcast.csv): ").strip()
            if not filename:
                filename = "translated_podcast.csv"
            if not filename.endswith('.csv'):
                filename += '.csv'
            return filename    
# The main body
if __name__ == "__main__":
    print('--- start of the podcast translator project ---')
    url = input("Enter the URL of the podcast: ")

    try:
        # Download the audio
        audio_path = download_audio(url)

        # Transcribe the audio
        chunks = transcribe_audio(audio_path)

        # pandas 
        df = pd.DataFrame(chunks)

        # translation (اصلاح شده به صورت دسته‌ای)
        print("\nTranslating...")
        
        english_list = df['text'].tolist()
        translated_list = translate_bulk(english_list)
        
        # if the number of translated lines is less than the number of original lines
        if len(translated_list) < len(english_list):
            translated_list += [""] * (len(english_list) - len(translated_list))
        
        df['translation'] = translated_list[:len(english_list)]

        

        filename = get_output_filename()
        
        df.to_csv(filename, index=False, encoding='utf-8-sig')  # Save to CSV
        
        print(f"--- Translated podcast saved to {filename} ---")
        # output
        print("\n --- جدول نهایی پروژه ---")
        pd.set_option('display.max_colwidth', None)  
        pd.set_option('display.max_columns', None)   
        pd.set_option('display.width', 1000)
        print(df)
        
        # clean up
        if os.path.exists(audio_path):
            os.remove(audio_path)
          
    except Exception as e:
        print(f"Error: {e}")