# 🎧 AI Podcast Translator (English → Persian)

Translate podcast transcript segments from **English to Persian (Farsi)** using the **NVIDIA AI API** powered by **Meta Llama 3.1 70B Instruct**.

This project demonstrates how to integrate a Large Language Model (LLM) into a Python application to automatically translate podcast transcripts while preserving a clean and extensible workflow.

---

## ✨ Features

* 🌍 Translate podcast transcripts from English to Persian
* 🤖 Powered by NVIDIA AI API (Meta Llama 3.1 70B Instruct)
* 🔐 Secure API key management with `.env`
* 📊 Store transcript data using Pandas DataFrames
* ⚡ Simple and lightweight Python implementation
* 🔄 Easily extendable for larger datasets or subtitle files

---

## 🛠 Tech Stack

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
├── main.py
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/naziwoprc/podcast-translator.git
cd podcast-translator
```

### 2. Install dependencies

```bash
pip install pandas requests python-dotenv
```

### 3. Create a `.env` file

```env
NVIDIA_API_KEY=your_api_key_here
```

### 4. Run the project

```bash
python main.py
```

---

## 📥 Example Input

```python
podcast_chunks = [
    {
        "start": "00:00",
        "end": "06:25",
        "text": "Metallica - Nothing Else Matters"
    },
    {
        "start": "00:00",
        "end": "02:47",
        "text": "System Of A Down - Lonely Day"
    }
]
```

---

## 📤 Example Output

```text
start    end                              text                         translation
00:00   06:25   Metallica - Nothing Else Matters     متالیکا - هیچ چیز دیگری اهمیت ندارد
00:00   02:47   System Of A Down - Lonely Day         روزی تنها
```

---

## ⚙️ How It Works

1. Load podcast transcript segments into a Pandas DataFrame.
2. Read the NVIDIA API key from the `.env` file.
3. Send each transcript line to the NVIDIA AI API.
4. Generate a fluent Persian translation using Meta Llama 3.1 70B Instruct.
5. Store the translated results in a new DataFrame column.
6. Display or export the translated data.

---

## 🚀 Future Improvements

* Support `.srt` subtitle files
* Export translations to CSV or Excel
* Batch processing for long podcasts
* Streamlit web interface
* Multi-language translation support
* Translation progress indicator
* Error handling and retry mechanism

---

## 🤝 Contributing

Contributions, issues, and feature requests are always welcome.

If you'd like to improve this project, feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.
