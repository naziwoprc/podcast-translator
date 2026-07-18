# 🎙️ AI Podcast Translator (English → Persian)

A simple Python project that translates podcast transcripts from **English to Persian (Farsi)** using the **NVIDIA AI API** with the **Llama 3.1 70B Instruct** model.

The project reads podcast transcript segments, sends each line to the NVIDIA API, and generates fluent Persian translations, storing the results in a Pandas DataFrame.

---

## ✨ Features

* Translate podcast transcript segments into natural Persian.
* Uses **Meta Llama 3.1 70B Instruct** through the NVIDIA API.
* Secure API key management using `.env`.
* Organizes transcript data with **Pandas**.
* Easy to extend for larger transcripts or subtitle files.

---

## 🛠 Technologies

* Python 3
* Pandas
* Requests
* python-dotenv
* NVIDIA AI API
* Meta Llama 3.1 70B Instruct

---

## 📂 Project Structure

```text
podcast-translator/
│
├── main.py
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/podcast-translator.git

cd podcast-translator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
NVIDIA_API_KEY=your_api_key_here
```

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

Example input:

```python
podcast_chunks = [
    {
        "start": "00:00",
        "end": "06:25",
        "text": "Metallica - Nothing Else Matters"
    }
]
```

Example output:

| Start | End   | Original                         | Persian Translation                 |
| ----- | ----- | -------------------------------- | ----------------------------------- |
| 00:00 | 06:25 | Metallica - Nothing Else Matters | متالیکا - هیچ چیز دیگری اهمیت ندارد |

---

## 🔄 How It Works

1. Load podcast transcript segments.
2. Read the NVIDIA API key from the `.env` file.
3. Send each transcript line to the NVIDIA Llama model.
4. Receive a fluent Persian translation.
5. Store the translated text in a Pandas DataFrame.

---

## 🚀 Possible Improvements

* Support full subtitle files (`.srt`)
* Export translations to CSV or Excel
* Batch translation for long podcasts
* Add a Streamlit web interface
* Preserve timestamps in subtitle output
* Support multiple target languages

---

## 📄 License

This project is available under the MIT License.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to open an issue or submit a pull request.
