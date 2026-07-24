import os
import logging
import requests
import pandas as pd
from dotenv import load_dotenv
import whisper
import yt_dlp
import time

logging.basicConfig(
    filename="podcast_translator.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

load_dotenv()

FFMPEG_PATH = os.getenv("FFMPEG_PATH")
if FFMPEG_PATH:
    os.environ["PATH"] += os.path.pathsep + FFMPEG_PATH


# taking the audio from the source
def download_audio(youtube_url):
    logging.info("--- start download audio ---")
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": "podcast_audio.%(ext)s",
        "nocheckcertificate": True,
        "ffmpeg_location": FFMPEG_PATH,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_url])
    logging.info("--- end download audio ---")
    return "podcast_audio.mp3"


def transcribe_audio(audio_file):
    logging.info("--- start transcribe audio ---")
    model = whisper.load_model("base")
    result = model.transcribe(audio_file)

    chunks = []
    for segment in result["segments"]:

        chunks.append(
            {
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"].strip(),
            }
        )
    return chunks


def format_timestamp(sec):
    hours = int(sec // 3600)
    minutes = int((sec % 3600) // 60)
    seconds_time = int(sec % 60)
    milliseconds = int((sec - int(sec)) * 1000)
    return f"{hours:02}:{minutes:02}:{seconds_time:02},{milliseconds:03}"


def export_to_srt(df, output_file):
    # open the output file
    with open(output_file, "w", encoding="utf-8") as f:
        for index, row in df.iterrows():
            subtitle_number = index + 1
            # format start time
            start_time = format_timestamp(row["start"])

            # format end time
            end_time = format_timestamp(row["end"])

            # write subtitle number
            f.write(f"{subtitle_number}\n")

            # write time range
            f.write(f"{start_time} --> {end_time}\n")

            # write the translated text
            translation = row.get("translation", "").strip()
            if translation:
                f.write(f"{translation}\n")
            else:
                f.write("[ترجمه نشده]\n")

            # add a blank line after each subtitle entry
            f.write("\n")


# translation with the help of llama model
API_KEY = os.getenv("NVIDIA_API_KEY")
URL = "https://integrate.api.nvidia.com/v1/chat/completions"

headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def translate_bulk(english_lines):
    response = None  # Initialize response to None
    logging.info(f"--- Sending {len(english_lines)} lines to Llama at once... ---")

    prompt = (
        "You are a fluent Persian translator. Translate the following podcast/lyrics lines into natural Persian. "
        "Keep the exact same number of lines. Do not add explanations. "
        "Here is the text:\n" + "\n".join(english_lines)
    )

    payload = {
        "model": "meta/llama-3.1-70b-instruct",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
        "max_tokens": 4000,
    }

    for attempt in range(3):  # Retry up to 3 times

        try:
            response = requests.post(
                URL, headers=headers, json=payload, timeout=30
            )  # Set a timeout for the request
            if response.status_code == 200:
                result_json = response.json()
                translated_text = result_json["choices"][0]["message"][
                    "content"
                ].strip()

                logging.info("Translation completed successfully.")
                return translated_text.split("\n")
            else:
                logging.warning(f"Attempt {attempt + 1}: Status {response.status_code}")
                if attempt < 2:
                    time.sleep(2)  # Wait before retrying

        except Exception as e:
            status = response.status_code if response else "No Response"

            logging.warning(
                f"Attempt {attempt + 1}/3 failed ({status}): {e}. Retrying..."
            )
            if attempt < 2:
                time.sleep(2)  # Wait before retrying
                continue

    if response is not None:
        logging.error("Translation failed after 3 attempts.")
        return [f"API Error: {response.status_code}"] * len(english_lines)
    else:
        logging.error("Translation failed after 3 attempts.")
        return ["[ترجمه نشده]"] * len(english_lines)


def get_output_filename():
    filename = input("Enter file name base: ").strip()
    if not filename:
        filename = "translated_podcast"
    return filename


# The main body
if __name__ == "__main__":
    logging.info("--- start of the podcast translator project ---")
    url = input("Enter the URL of the podcast: ")
    audio_path = None  # Initialize audio_path to None

    try:
        # Download the audio
        audio_path = download_audio(url)

        # Transcribe the audio
        chunks = transcribe_audio(audio_path)

        # pandas
        df = pd.DataFrame(chunks)

        # translation (اصلاح شده به صورت دسته‌ای)
        logging.info("Starting translation...")

        english_list = df["text"].tolist()
        translated_list = translate_bulk(english_list)

        # if the number of translated lines is less than the number of original lines
        if len(translated_list) < len(english_list):
            translated_list += [""] * (len(english_list) - len(translated_list))

        df["translation"] = translated_list[: len(english_list)]

        filename = get_output_filename()
        file_csv = filename + (".csv")
        file_srt = filename + (".srt")

        df.to_csv(file_csv, index=False, encoding="utf-8-sig")  # Save to CSV
        export_to_srt(df, file_srt)  # Save to SRT

        logging.info(f"CSV saved to {file_csv}")
        logging.info(f"SRT saved to {file_srt}")
        # output

        logging.info(f"Generated DataFrame with {len(df)} rows.")

    except Exception:
        logging.exception("Unexpected error")

    finally:
        # clean up
        if audio_path and os.path.exists(audio_path):
            try:
                os.remove(audio_path)
                logging.info(f"--- Cleaned up: {audio_path} ---")

            except OSError as e:
                logging.error(f"Cleanup failed: {e}")

        logging.info("--- Program finished ---")
