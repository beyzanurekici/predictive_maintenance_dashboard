import streamlit as st
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1️⃣ Model yükleme
# -----------------------------
model_path = os.path.join(os.path.dirname(__file__), 'failure_model.pkl')
model = joblib.load(model_path)

st.title("Predictive Maintenance Dashboard")
st.write("Makine arızası tahmin simülasyonu")

# -----------------------------
# 2️⃣ Tahmin input alanları
# -----------------------------
temperature = st.number_input("Temperature (°C)", min_value=0, max_value=150, value=70)
vibration = st.number_input("Vibration (mm/s)", min_value=0.0, max_value=20.0, value=5.0)
current = st.number_input("Current (A)", min_value=0.0, max_value=50.0, value=10.0)

if st.button("Tahmin Et"):
    input_df = pd.DataFrame([[temperature, vibration, current]],
                            columns=['temperature','vibration','current'])
    prediction = model.predict(input_df)[0]
    proba = model.predict_proba(input_df)[0][1]  # arıza olasılığı
    if prediction == 1:
        st.error(f"Arıza olasılığı: %{proba*100:.1f} - Dikkat! Arıza riski yüksek.")
    else:
        st.success(f"Arıza olasılığı: %{proba*100:.1f} - Durum normal.")

# -----------------------------
# 3️⃣ Simülasyon verilerini yükleme ve tablo
# -----------------------------
data_path = os.path.join(os.path.dirname(__file__), '../data/machine_data.csv')
df = pd.read_csv(data_path)

st.subheader("Simülasyon Verileri (İlk 10 Satır)")
st.dataframe(df.head(10))

# -----------------------------
# 4️⃣ Sıcaklık dağılımı grafiği
# -----------------------------
st.subheader("Sıcaklık Dağılımı Grafiği")
fig, ax = plt.subplots(figsize=(8,4))
sns.histplot(df['temperature'], bins=30, kde=True, ax=ax)
st.pyplot(fig)

# -----------------------------
# 5️⃣ Titreşim vs arıza durumu kutu grafiği
# -----------------------------
st.subheader("Titreşim vs Arıza Durumu")
fig2, ax2 = plt.subplots(figsize=(8,4))
sns.boxplot(x='failure', y='vibration', data=df, ax=ax2)
st.pyplot(fig2)