import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib

# Veri yükle
df = pd.read_csv('../data/machine_data.csv')

# Özellikler ve hedef
X = df[['temperature', 'vibration', 'current']]
y = df['failure']

# Veriyi eğitim ve test olarak ayır
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model oluştur ve eğit
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Test verisi ile tahmin
y_pred = model.predict(X_test)

# Başarı ölçümleri
accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)
print(f"Model doğruluk oranı: {accuracy:.2f}")
print("Confusion Matrix:")
print(cm)

# Modeli data/ klasörüne kaydetme
current_dir = os.path.dirname(os.path.abspath(__file__))  # src klasörü
data_dir = os.path.join(current_dir, '../data')           # src/../data
os.makedirs(data_dir, exist_ok=True)                      # klasör yoksa oluştur

model_path = os.path.join(data_dir, 'failure_model.pkl')
joblib.dump(model, model_path)

print(f"Model '{model_path}' olarak kaydedildi.")