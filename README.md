# 🐜 Karınca Kolonisi Optimizasyonu - Konya Yemek Dağıtım Rotası

## 📋 Proje Özeti

Bu proje, **Ant Colony Optimization (ACO)** algoritması kullanarak Konya'daki 20 öğrenci yurduna yapılacak yemek dağıtımının en kısa rotasını hesaplayan akademik bir uygulamadır.

**Google Maps API** ile gerçek sürüş mesafeleri kullanılarak TSP (Travelling Salesman Problem) çözümü yapılmaktadır.

---

## 🎯 Proje Hedefleri

- ✅ Toplam dağıtım mesafesini minimize etmek
- ✅ Yakıt maliyetini düşürmek
- ✅ Teslimat süresini optimize etmek
- ✅ Yemeklerin soğumasını önlemek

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
├── .gitignore             # Git ignore kuralları
├── README.md              # Bu dosya
└── .streamlit/
    └── secrets.toml       # API anahtarı (GİZLİ)
```

---

## 🚀 Kurulum

### 1. Gerekli Paketleri Yükleyin

```powershell
pip install -r requirements.txt
```

### 2. Google Maps API Key Alın

1. [Google Cloud Console](https://console.cloud.google.com/) adresine gidin
2. Yeni bir proje oluşturun
3. **APIs & Services** > **Credentials** bölümüne gidin
4. **Create Credentials** > **API Key** seçin
5. Aşağıdaki API'leri aktif edin:
   - ✅ **Geocoding API**
   - ✅ **Distance Matrix API**

### 3. API Anahtarını Yapılandırın

`.streamlit/secrets.toml` dosyasını açın ve API anahtarınızı ekleyin:

```toml
GOOGLE_MAPS_API_KEY = "AIzaSy..."
```

⚠️ **ÖNEMLİ:** Bu dosyayı asla GitHub'a yüklemeyin!

---

## ▶️ Çalıştırma

```powershell
streamlit run app.py
```

Tarayıcınızda otomatik olarak `http://localhost:8501` açılacaktır.

---

## 🐜 ACO Algoritması Parametreleri

| Parametre | Açıklama | Varsayılan Değer |
|-----------|----------|------------------|
| **Alpha (α)** | Feromon etkisi - Geçmiş deneyimlerin önemi | 1.0 |
| **Beta (β)** | Mesafe etkisi - Yakın lokasyonların önemi | 2.0 |
| **Rho (ρ)** | Buharlaşma oranı - Eski bilgilerin unutulma hızı | 0.5 |
| **Karınca Sayısı** | Her iterasyonda çözüm arayan karınca sayısı | 20 |
| **İterasyon** | Algoritmanın tekrar sayısı | 100 |

---

## 📊 Uygulama Özellikleri

### ✅ Gerçekleştirilen İşlevler

1. **Geocoding**: 21 lokasyonun (1 merkez + 20 yurt) koordinatlarını alır
2. **Distance Matrix**: Google Maps'ten gerçek sürüş mesafelerini hesaplar
3. **ACO Optimizasyonu**: En kısa rotayı bulur
4. **Görselleştirme**:
   - 🗺️ İnteraktif harita (Folium)
   - 📈 Yakınsama grafiği (Matplotlib)
   - 📋 Rota detay tablosu

### 📈 Çıktılar

- ✅ Optimum rota sıralaması
- ✅ Toplam mesafe (km)
- ✅ İterasyon bazlı iyileşme grafiği
- ✅ Harita üzerinde görsel rota
- ✅ Yakıt tüketimi ve maliyet tahmini

---

## 🧪 Örnek Kullanım Senaryosu

**Senaryo:** Konya merkezden çıkan bir yemek dağıtım aracı, 20 öğrenci yurduna yemek dağıtacak.

**Adımlar:**

1. Uygulamayı başlatın
2. Sol menüden ACO parametrelerini ayarlayın
3. "Algoritmayı Başlat" butonuna tıklayın
4. Sonuçları inceleyin:
   - En kısa rota
   - Toplam mesafe
   - Harita üzerinde görselleştirme

---

## 🔬 Algoritma Detayları

### ACO Çalışma Prensibi

1. **Başlangıç**: Her karınca rastgele bir rota oluşturur
2. **Feromon Bırakma**: Kısa rotalar daha fazla feromon bırakır
3. **Olasılıksal Seçim**: Sonraki karıncalar feromon yoğunluğuna göre karar verir
4. **Buharlaşma**: Eski feromonlar zamanla azalır
5. **İterasyon**: Süreç tekrarlanır ve en iyi rota ortaya çıkar

### Matematiksel Model

**Olasılık Fonksiyonu:**

```
P(i,j) = (τ_ij^α * η_ij^β) / Σ(τ_ik^α * η_ik^β)
```

- `τ_ij`: i-j arasındaki feromon yoğunluğu
- `η_ij`: i-j arasındaki görünürlük (1/mesafe)
- `α`: Feromon etkisi
- `β`: Mesafe etkisi

**Feromon Güncelleme:**

```
τ_ij = (1 - ρ) * τ_ij + Δτ_ij
Δτ_ij = Q / L
```

- `ρ`: Buharlaşma oranı
- `Q`: Feromon yoğunluğu sabiti
- `L`: Tur mesafesi

---

## 📍 Konya Lokasyonları

Proje kapsamında kullanılan 21 lokasyon:

1. Merkez Depo (Başlangıç noktası)
2. KYK Alaeddin Keykubat Yurdu
3. KYK Selçuklu Yurdu
4. KYK Mevlana Yurdu
5. Özel Bilim Yurdu
6. ... (toplam 20 yurt)

---

## 🛡️ Güvenlik

- ✅ API anahtarı kod içinde yer almaz
- ✅ `.gitignore` ile secrets.toml korunur
- ✅ Environment variables kullanılır

---

## 📝 Geliştirici Notları

### Optimizasyon İpuçları

- **Karınca sayısını artırın** → Daha iyi çözüm, daha uzun süre
- **İterasyon sayısını artırın** → Daha fazla yakınsama
- **Beta değerini artırın** → Yakın mesafelere daha fazla öncelik
- **Rho değerini düşürün** → Feromonlar daha uzun kalır

### Performans

- Google Maps API çağrıları 1-2 dakika sürebilir
- Distance Matrix API limitleri nedeniyle batch işleme yapılır
- Büyük şehir sayıları için API quota kontrolü gerekebilir

---

## 🎓 Akademik Referanslar

- Dorigo, M., & Stützle, T. (2004). *Ant Colony Optimization*. MIT Press.
- Lawler, E. L., et al. (1985). *The Traveling Salesman Problem*. Wiley.

---

## 📧 İletişim

Proje ile ilgili sorularınız için:
- 📧 Email: [email korumalı]
- 🎓 Ders: Optimizasyon Algoritmaları
- 🏫 Üniversite: [Üniversite Adı]

---

## 📄 Lisans

Bu proje akademik amaçlı geliştirilmiştir.

---

**⭐ Başarılı bir optimizasyon!**
