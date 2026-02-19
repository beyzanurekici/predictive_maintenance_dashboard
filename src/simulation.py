import pandas as pd
import numpy as np

# Veri sayısı
n_samples = 1000

# Random veri üretimi
np.random.seed(42)  # Tekrar üretilebilirlik için

temperature = np.random.normal(loc=70, scale=5, size=n_samples)  # Ortalama 70°C
vibration = np.random.normal(loc=5, scale=1.5, size=n_samples)   # Ortalama 5 mm/s
current = np.random.normal(loc=10, scale=2, size=n_samples)      # Ortalama 10 A

# Arıza durumu: rastgele, ama yüksek titreşim ve sıcaklık arıza olasılığını artırıyor
failure = ((temperature > 75) & (vibration > 6)).astype(int)

# DataFrame oluştur
df = pd.DataFrame({
    'temperature': temperature,
    'vibration': vibration,
    'current': current,
    'failure': failure
})

# CSV olarak kaydet
df.to_csv('../data/machine_data.csv', index=False)

print("Veri simülasyonu tamamlandı ve 'data/machine_data.csv' kaydedildi.")