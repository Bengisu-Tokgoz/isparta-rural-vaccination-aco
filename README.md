# 🐜 Karınca Kolonisi Optimizasyonu - Isparta Kırsal Aşı Dağıtım Rotası

## 📋 Proje Özeti

Bu proje, **Ant Colony Optimization (ACO)** algoritması ile Isparta il merkezinden çıkan bir sağlık bakanlığı ekibinin, kırsaldaki 15 köyde çocuklara aşı yapmak için en kısa rotayı bulmasını sağlar.

**Google Maps API** ile köyler arası gerçek sürüş mesafeleri kullanılarak TSP (Travelling Salesman Problem) çözümü yapılır.

---

## 🎯 Proje Hedefleri

- ✅ Toplam yolculuk mesafesini veya süreyi minimize etmek
- ✅ Zaman ve yakıt maliyetini azaltmak
- ✅ Aşı ekibinin verimliliğini artırmak

---

## 🛠️ Teknolojiler

- **Python 3.9+**
- **Streamlit** - Web arayüzü
- **Google Maps API** - Gerçek mesafe hesaplama
  - Geocoding API
  - Distance Matrix API
- **NumPy** - Matris işlemleri
- **Pandas** - Veri işleme
- **Folium** - Harita görselleştirme
- **Matplotlib** - Grafik çizimi

---

## 📁 Dosya Yapısı

```
project/
├── app.py                  # Ana Streamlit uygulaması
├── aco.py                  # ACO algoritması implementasyonu
├── google_maps.py          # Google Maps API servisi
├── visualization.py        # Görselleştirme fonksiyonları
├── requirements.txt        # Python bağımlılıkları
├── .gitignore              # Git ignore kuralları
├── README.md               # Bu dosya
└── .streamlit/
    └── secrets.toml        # API anahtarı (GİZLİ)
```

---

## 🚀 Kurulum

### 1. Gerekli Paketleri Yükleyin

```powershell
pip install -r requirements.txt
```

### 2. Google Maps API Key Alın

- [Google Cloud Console](https://console.cloud.google.com/) üzerinden bir API anahtarı oluşturun.
- `.streamlit/secrets.toml` dosyasına aşağıdaki gibi ekleyin:

```
[GOOGLE_MAPS_API_KEY]
GOOGLE_MAPS_API_KEY = "YOUR_API_KEY_HERE"
```

---

## 🗺️ Senaryo ve Kullanım

### Senaryo
Bir sağlık bakanlığı ekibi, Isparta il merkezinden çıkıp aşağıdaki köylerde çocuklara aşı yapacaktır:

- Isparta İl Merkezi (Başlangıç)
- Aksu Köyü
- Atabey Köyü
- Eğirdir Köyü
- Gelendost Köyü
- Gönen Köyü
- Keçiborlu Köyü
- Senirkent Köyü
- Sütçüler Köyü
- Şarkikaraağaç Köyü
- Uluborlu Köyü
- Yalvaç Köyü
- Yenişarbademli Köyü
- Kuleönü Köyü
- Savköy Köyü
- Gölcük Köyü

Amaç: İl merkezinden çıkıp tüm köyleri dolaşıp tekrar merkeze dönen en kısa rotayı bulmak.

### Adımlar
1. **Köy Listesinin Belirlenmesi**
    - Köylerin adresleri ve isimleri kodda tanımlıdır.
2. **Google Maps API ile Mesafe Hesabı**
    - Köyler arası yol mesafeleri (driving distance) alınarak mesafe matrisi oluşturulur.
3. **Karınca Kolonisi Algoritması (ACO)**
    - Python ile en kısa turu bulan ACO algoritması çalıştırılır.
    - Parametreler (α, β, buharlaşma oranı, karınca sayısı, iterasyon sayısı) kullanıcı tarafından ayarlanabilir.
4. **Streamlit Arayüzü**
    - Kullanıcı köyleri görür, algoritmayı başlatır, sonuçları harita ve grafik olarak izler.
    - Zorunlu özellikler:
        - En kısa yolun harita üzerinde çizimi
        - İterasyonlara göre en kısa mesafe grafiği
        - Parametre ayarları
5. **Gizlilik ve Güvenlik**
    - API anahtarınızı gizli dosyada tutun, .gitignore ile koruyun.

---

## 📊 Arayüz Özellikleri
- Köy listesi ve harita
- Parametre ayarları (karınca sayısı, iterasyon, α, β, buharlaşma oranı)
- En kısa yolun harita üzerinde gösterimi
- İterasyonlara göre mesafe grafiği

---

## ⚠️ Notlar
- API anahtarınızı kimseyle paylaşmayın.
- Her öğrenci kendi anahtarını kullanmalıdır.
- Fazladan köy ekleyebilirsiniz.

---

## Lisans
MIT
