import os
import logging
import requests
import pandas as pd
from dotenv import load_dotenv
import whisper
import yt_dlp
import time
import re

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("podcast_translator.log"),
        logging.StreamHandler(),
    ],
)

load_dotenv()

FFMPEG_PATH = os.getenv("FFMPEG_PATH")
if FFMPEG_PATH:
    os.environ["PATH"] += os.path.pathsep + FFMPEG_PATH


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
    with open(output_file, "w", encoding="utf-8") as f:
        for index, row in df.iterrows():
            subtitle_number = index + 1
            start_time = format_timestamp(row["start"])
            end_time = format_timestamp(row["end"])

            f.write(f"{subtitle_number}\n")
            f.write(f"{start_time} --> {end_time}\n")

            translation = row.get("translation", "").strip()
            if translation:
                f.write(f"{translation}\n")
            else:
                f.write("[ترجمه نشده]\n")

            f.write("\n")


API_KEY = os.getenv("NVIDIA_API_KEY")
URL = "https://integrate.api.nvidia.com/v1/chat/completions"

headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def translate_bulk(english_lines):
    response = None
    logging.info(f"--- Sending {len(english_lines)} lines to Llama ---")

    numbered_lines = "\n".join(f"{i+1}. {line}" for i, line in enumerate(english_lines))
    prompt = (
        "You are a fluent Persian translator. "
        "Translate EACH line separately into Persian. "
        "Return EXACTLY one translation per line, numbered the same way. "
        "Format: '1. [translation]' then newline, then '2. [translation]', etc. "
        "Do NOT combine lines. Do NOT add extra text. "
        "Here is the text:\n" + numbered_lines
    )

    payload = {
        "model": "meta/llama-3.1-70b-instruct",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
        "max_tokens": 4000,
    }

    for attempt in range(3):
        try:
            response = requests.post(URL, headers=headers, json=payload, timeout=60)
            if response.status_code == 200:
                translated_text = response.json()["choices"][0]["message"][
                    "content"
                ].strip()

                raw_lines = re.split(r"\r?\n|\r", translated_text)
                raw_lines = [line.strip() for line in raw_lines if line.strip()]

                parsed = []
                for line in raw_lines:
                    match = re.match(r"^\d+\.\s*(.*)$", line)
                    if match:
                        parsed.append(match.group(1).strip())
                    else:
                        parsed.append(line.strip())

                if len(parsed) == len(english_lines):
                    logging.info("Translation successful.")
                    return parsed
                else:
                    logging.warning(
                        f"Line count mismatch: expected {len(english_lines)}, got {len(parsed)}"
                    )
                    if len(parsed) < len(english_lines):
                        parsed += ["[ترجمه نشده]"] * (len(english_lines) - len(parsed))
                    else:
                        parsed = parsed[: len(english_lines)]
                    return parsed

            else:
                logging.warning(f"Attempt {attempt + 1}: Status {response.status_code}")
                if attempt < 2:
                    time.sleep(2)

        except Exception as e:
            status = response.status_code if response else "No Response"
            logging.warning(f"Attempt {attempt + 1}/3 failed ({status}): {e}")
            if attempt < 2:
                time.sleep(2)

    logging.error("Translation failed after 3 attempts.")
    return ["[ترجمه نشده]"] * len(english_lines)


def get_output_filename():
    filename = input("Enter file name base: ").strip()
    if not filename:
        filename = "translated_podcast"
    return filename


if __name__ == "__main__":
    logging.info("--- start of the podcast translator project ---")
    url = input("Enter the URL of the podcast: ")
    audio_path = None

    try:
        audio_path = download_audio(url)
        chunks = transcribe_audio(audio_path)
        df = pd.DataFrame(chunks)

        logging.info("Starting translation...")
        english_list = df["text"].tolist()
        translated_list = translate_bulk(english_list)

        if len(translated_list) < len(english_list):
            translated_list += [""] * (len(english_list) - len(translated_list))

        df["translation"] = translated_list[: len(english_list)]

        filename = get_output_filename()
        file_csv = filename + ".csv"
        file_srt = filename + ".srt"

        df.to_csv(file_csv, index=False, encoding="utf-8-sig")
        export_to_srt(df, file_srt)

        logging.info(f"Saved: {file_csv} and {file_srt}")

    except Exception:
        logging.exception("Unexpected error")

    finally:
        if audio_path and os.path.exists(audio_path):
            try:
                os.remove(audio_path)
                logging.info(f"Cleaned up: {audio_path}")
            except OSError as e:
                logging.error(f"Cleanup failed: {e}")

        logging.info("--- Program finished ---")
