"""
Google Maps API entegrasyonu
Geocoding ve Distance Matrix işlemleri için kullanılır
"""

import googlemaps
import numpy as np
from typing import List, Tuple, Dict
import streamlit as st


class GoogleMapsService:
    """Google Maps API ile iletişim kuran servis sınıfı"""
    
    def __init__(self, api_key: str):
        """
        GoogleMapsService başlatıcı
        
        Args:
            api_key: Google Maps API anahtarı
        """
        self.client = googlemaps.Client(key=api_key)
    
    def get_coordinates(self, address: str) -> Tuple[float, float]:
        """
        Adres bilgisinden koordinat (lat, lng) elde eder
        
        Args:
            address: Aranacak adres string'i
            
        Returns:
            (latitude, longitude) tuple'ı
        """
        try:
            geocode_result = self.client.geocode(address)
            if geocode_result:
                location = geocode_result[0]['geometry']['location']
                return (location['lat'], location['lng'])
            else:
                raise ValueError(f"Adres bulunamadı: {address}")
        except Exception as e:
            st.error(f"Geocoding hatası: {e}")
            raise
    
    def get_distance_matrix(self, locations: List[Dict]) -> np.ndarray:
        """
        Lokasyonlar arası GERÇEK sürüş mesafelerini hesaplar (driving distance)
        
        Args:
            locations: [{'name': str, 'lat': float, 'lng': float}, ...] formatında lokasyon listesi
            
        Returns:
            NxN numpy array - mesafe matrisi (metre cinsinden)
        """
        n = len(locations)
        distance_matrix = np.zeros((n, n))
        
        # Koordinatları hazırla
        coords = [(loc['lat'], loc['lng']) for loc in locations]
        
        # Google Maps API'nin batch limiti nedeniyle parça parça istek atıyoruz
        # Her seferinde maksimum 25 element (5x5 veya 10x10 gibi)
        batch_size = 10
        
        try:
            for i in range(0, n, batch_size):
                origins_batch = coords[i:min(i + batch_size, n)]
                
                for j in range(0, n, batch_size):
                    destinations_batch = coords[j:min(j + batch_size, n)]
                    
                    # Distance Matrix API çağrısı - DRIVING mode
                    result = self.client.distance_matrix(
                        origins=origins_batch,
                        destinations=destinations_batch,
                        mode="driving",  # GERÇEK sürüş mesafesi
                        units="metric"
                    )
                    
                    # Sonuçları parse et
                    for origin_idx, row in enumerate(result['rows']):
                        for dest_idx, element in enumerate(row['elements']):
                            actual_i = i + origin_idx
                            actual_j = j + dest_idx
                            
                            if element['status'] == 'OK':
                                # Mesafeyi metre cinsinden al
                                distance_matrix[actual_i][actual_j] = element['distance']['value']
                            else:
                                # Eğer rota bulunamazsa çok büyük bir değer koy
                                distance_matrix[actual_i][actual_j] = 999999999
            
            return distance_matrix
            
        except Exception as e:
            st.error(f"Distance Matrix hatası: {e}")
            raise
    
    def get_distance_matrix_km(self, locations: List[Dict]) -> np.ndarray:
        """
        Mesafe matrisini kilometre cinsinden döndürür
        
        Args:
            locations: Lokasyon listesi
            
        Returns:
            NxN numpy array - mesafe matrisi (km cinsinden)
        """
        distance_matrix_m = self.get_distance_matrix(locations)
        return distance_matrix_m / 1000.0  # metre -> km


def get_konya_student_dormitories() -> List[Dict[str, str]]:
    """
    Konya'daki 20 öğrenci yurdunun adresleri
    
    Returns:
        Lokasyon bilgileri (name, address)
    """
    dormitories = [
        {
            "name": "Merkez Depo (Başlangıç)",
            "address": "Mevlana Cd., Karatay/Konya"
        },
        {
            "name": "KYK Alaeddin Keykubat Yurdu",
            "address": "Parsana Mahallesi, Konya"
        },
        {
            "name": "KYK Selçuklu Yurdu",
            "address": "Selçuklu, Konya"
        },
        {
            "name": "KYK Mevlana Yurdu",
            "address": "Aziziye Mahallesi, Meram/Konya"
        },
        {
            "name": "Özel Bilim Yurdu",
            "address": "Feritpaşa Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Akabe Öğrenci Yurdu",
            "address": "Beyhekim Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Şems-i Tebrizi Yurdu",
            "address": "Horozluhan Mahallesi, Karatay/Konya"
        },
        {
            "name": "Yıldız Öğrenci Apartı",
            "address": "Bosna Hersek Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Medine Kız Yurdu",
            "address": "Dumlupınar Mahallesi, Meram/Konya"
        },
        {
            "name": "Hacıveyiszade Yurdu",
            "address": "Hacıveyiszade Mahallesi, Karatay/Konya"
        },
        {
            "name": "Başak Öğrenci Evi",
            "address": "Fevzi Çakmak Mahallesi, Karatay/Konya"
        },
        {
            "name": "Gençlik Kampüsü",
            "address": "Sancak Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Nur Öğrenci Yurdu",
            "address": "Sahip Ata Mahallesi, Meram/Konya"
        },
        {
            "name": "Üniversite Öğrenci Apartı",
            "address": "Yazır Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Kardeşlik Yurdu",
            "address": "Şeker Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Akademi Öğrenci Yurdu",
            "address": "Hanaybaşı Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Beyaz Zambak Kız Yurdu",
            "address": "Bedir Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Genç KOMEK Yurdu",
            "address": "Yeni Meram, Meram/Konya"
        },
        {
            "name": "Öğrenci Konakları",
            "address": "Erenköy Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Karaman Yolu Öğrenci Evi",
            "address": "Hacıkaymak Mahallesi, Selçuklu/Konya"
        },
        {
            "name": "Otogar Öğrenci Apartı",
            "address": "Türmeyik Mahallesi, Karatay/Konya"
        }
    ]
    
    return dormitories
