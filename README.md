# 🎧 AI Podcast & Lyrics Translator

یک ابزار پایتونی هوشمند و کاربردی برای پردازش، سازماندهی و ترجمه خودکار خطوط پادکست‌ها یا متن ترانه‌ها (Lyrics) به زبان فارسی با استفاده از دیتامدل‌های قدرتمند هوش مصنوعی.

---

## 🚀 ویژگی‌های کلیدی
- 📊 **مدیریت هوشمند داده‌ها:** استفاده از کتابخانه **Pandas** برای ساختاردهی به زمان‌بندی (Start/End) و متون.
- 🤖 **ترجمه با هوش مصنوعی لاما:** اتصال به API انویدیا برای به‌کارگیری مدل قدرتمند `meta/llama-3.1-70b-instruct`.
- 🔒 **امنیت بالا:** جداسازی کامل کلیدهای امنیتی (API Keys) از کدهای اصلی با استفاده از فایل `.env`.
- ⚡ **توسعه‌پذیر:** قابلیت اعمال توابع شرطی و فیلترهای دلخواه روی ردیف‌های جدول با متد `.apply()`.

---

## 🛠 پیش‌نیازها و نصب

ابتدا پروژه را کلون کنید و به پوشه آن بروید:

```bash
git clone [https://github.com/naziwoprc/podcast-translator.git](https://github.com/naziwoprc/podcast-translator.git)
cd podcast-translator ` ``` `

یک محیط مجازی (Virtual Environment) بسازید و آن را فعال کنید:
python -m venv .venv
# در ویندوز:
.venv\Scripts\activate
# در مک یا لینوکس:
source .venv/bin/activate

کتابخانه‌های مورد نیاز را با استفاده از میرورهای سریع نصب کنید:
pip install pandas requests python-dotenv
🔑 تنظیمات امنیتی (Environment Variables)
یک فایل به نام .env در ریشه اصلی پروژه بسازید و کلید API انویدیا خود را در آن قرار دهید:
NVIDIA_API_KEY=your_nvidia_api_key_here
⚠️ توجه: فایل .env به صورت خودکار توسط فایل .gitignore فیلتر شده و روی مخزن گیت‌هاب شما آپلود نخواهد شد تا امنیت کلید شما حفظ شود.

💻 نحوه اجرا
برای اجرای پروژه و دیدن خروجی ترجمه در ترمینال، دستور زیر را ران کنید:
python main.py
نمونه خروجی جدول پانداس (DataFrame):
start    end                                              text                                 translation
0  00:00  06:25  Metallica - Nothing Else Matters (Traduction f...  متالیکا - هیچ چیز دیگر مهم نیست (ترجمه به فران...
1  00:00  02:47             System of a down - Lonely day (lyrics)           سیستم آف ا داون - روز تنهایی (متن ترانه)

🛠 تکنولوژی‌های استفاده شده
Python 3.x

Pandas (مدیریت و مهندسی داده‌ها)

Requests (ارتباط با API انویدیا)

Python-dotenv (مدیریت امن متغیرهای محیطی)

Nvidia API / Llama 3.1 (موتور هوش مصنوعی ترجمه)
