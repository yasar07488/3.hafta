import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

script_dizini = os.path.dirname(os.path.abspath(__file__))
csv_dosyasi = os.path.join(script_dizini, "ogrenci_sinav_notlari.csv")

if not os.path.exists(csv_dosyasi):
    print(f"Hata: {csv_dosyasi} bulunamadı. Lütfen önce veri_uretici.py dosyasını çalıştırın.")
    exit()

df_final = pd.read_csv(csv_dosyasi)

# 3. Matplotlib ile Görselleştirme
plt.figure(figsize=(12, 6))

# --- Matematik Notları Grafiği ---
plt.subplot(1, 2, 1)
# Verinin histogramını (sütun grafiğini) yoğunluk bazlı çizdiriyoruz
plt.hist(df_final['Matematik_Notu'], bins=30, color='purple', alpha=0.6, density=True)

# Çan eğrisinin (Normal Dağılım) tam çizgisini üstüne çizerek belirginleştiriyoruz
mu1, std1 = df_final['Matematik_Notu'].mean(), df_final['Matematik_Notu'].std()
xmin1, xmax1 = plt.xlim()  # x ekseninin mevcut min ve max değerlerini al
x1 = np.linspace(xmin1, xmax1, 100)
p1 = (1 / (std1 * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x1 - mu1) / std1) ** 2)
plt.plot(x1, p1, 'k', linewidth=2, label='Normal Dağılım Eğrisi')

plt.title('Matematik Notu Dağılımı')
plt.xlabel('Not (0-100)')
plt.ylabel('Yoğunluk')
plt.legend()
plt.grid(True, alpha=0.3)

# --- Okuma Notları Grafiği ---
plt.subplot(1, 2, 2)
plt.hist(df_final['Okuma_Notu'], bins=30, color='orange', alpha=0.6, density=True)

# Çan eğrisinin ikinci çizgisini çiziyoruz
mu2, std2 = df_final['Okuma_Notu'].mean(), df_final['Okuma_Notu'].std()
xmin2, xmax2 = plt.xlim()
x2 = np.linspace(xmin2, xmax2, 100)
p2 = (1 / (std2 * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x2 - mu2) / std2) ** 2)
plt.plot(x2, p2, 'k', linewidth=2, label='Normal Dağılım Eğrisi')

plt.title('Okuma Notu Dağılımı')
plt.xlabel('Not (0-100)')
plt.ylabel('Yoğunluk')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()

# Grafiği dosya olarak kaydetme
gorsel_adi = os.path.join(script_dizini, 'normal_dagilim_grafikleri.png')
plt.savefig(gorsel_adi)
print(f"Grafik '{gorsel_adi}' yoluna başarıyla kaydedildi.")
