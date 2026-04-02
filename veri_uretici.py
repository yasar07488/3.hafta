import pandas as pd
import os

# Dosyaların kodun bulunduğu klasöre kaydedilmesini garanti altına almak için dizin yolunu belirliyoruz.
script_dizini = os.path.dirname(os.path.abspath(__file__))

# 1. Gerçek Veri Setini İndirme
url = "https://raw.githubusercontent.com/rashida048/Datasets/master/StudentsPerformance.csv"

print("Gerçek veri seti (Öğrenci Sınav Notları) indiriliyor...")
df = pd.read_csv(url)

df_final = df[['math score', 'reading score']].rename(columns={
    'math score': 'Matematik_Notu',
    'reading score': 'Okuma_Notu'
})

# 2. CSV Dosyası Üretme
csv_dosyasi = os.path.join(script_dizini, "ogrenci_sinav_notlari.csv")
df_final.to_csv(csv_dosyasi, index=False)
print(f"Başarı: {len(df_final)} satırlı ve 2 değişkenli veri kümesi '{csv_dosyasi}' yoluna kaydedildi.")
