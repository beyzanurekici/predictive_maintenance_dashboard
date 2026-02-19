# Predictive Maintenance Dashboard

Bu proje, makinelerin sensör verilerini kullanarak arıza olasılıklarını tahmin eden bir öngörücü bakım (Predictive Maintenance) dashboard uygulamasıdır.

## Özellikler

- Makine sensör verileri (sıcaklık, titreşim, akım) ile arıza tahmini
- RandomForest makine öğrenmesi modeli
- Dashboard üzerinde interaktif tahmin alanları
- Tablo ve grafiklerle geçmiş simülasyon verilerini görselleştirme
- Streamlit kullanarak web arayüzü

## Kullanılan Teknolojiler

- Python 3
- Pandas, Matplotlib, Seaborn
- Scikit-learn
- Streamlit

## Kullanım

1. `dashboard` klasöründe `app.py` dosyasını açın
2. Terminalden çalıştırın: `streamlit run app.py`
3. Tarayıcı açılacak, sensör verilerini girip **Tahmin Et** butonuna basın

## Notlar

- `failure_model.pkl` ve `machine_data.csv` dosyaları `dashboard` ve `data` klasörlerinde olmalıdır.
- Büyük dosyalar GitHub’a yüklenmeyebilir; kullanıcı kendi modelini oluşturabilir.