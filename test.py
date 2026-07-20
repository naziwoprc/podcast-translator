import pandas as pd

podcast_chunks = [
    {'start': '00:00', 'end': '06:25', 'text': 'Metallica - Nothing Else Matters (Traduction francaise)'},
    {'start': '00:00', 'end': '02:47', 'text': 'System of a down - Lonely day (lyrics)'}
]

df = pd.DataFrame(podcast_chunks)

def My_first_translator(text):
    if 'Metallica' in text:
        return 'موسیقی متالیکا'
    else:
        return "موسیفی متفرقه"
    

df['translation'] = df['text'].apply(My_first_translator)



print("--- جدول نهایی با فیلتر شرطی ---")
print(df)

