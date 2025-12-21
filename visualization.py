"""
Görselleştirme modülü
Harita ve grafik çizimleri
"""

import folium
from folium import plugins
import matplotlib.pyplot as plt
import numpy as np
from typing import List, Dict
import streamlit as st


def harita_olustur(lokasyonlar: List[Dict], tur: List[int]) -> folium.Map:
    """
    Optimum rotayı haritada gösterir
    """
    # Harita merkezi
    merkez_enlem = np.mean([lok['lat'] for lok in lokasyonlar])
    merkez_boylam = np.mean([lok['lng'] for lok in lokasyonlar])
    
    # Harita oluştur
    harita = folium.Map(
        location=[merkez_enlem, merkez_boylam],
        zoom_start=12,
        tiles='OpenStreetMap'
    )
    
    # Renkler
    renkler = ['red', 'blue', 'green', 'purple', 'orange', 'darkred',
              'lightred', 'beige', 'darkblue', 'darkgreen', 'cadetblue',
              'darkpurple', 'white', 'pink', 'lightblue', 'lightgreen',
              'gray', 'black', 'lightgray']
    
    # Başlangıç noktası
    baslangic_lok = lokasyonlar[tur[0]]
    folium.Marker(
        location=[baslangic_lok['lat'], baslangic_lok['lng']],
        popup=f"<b>BAŞLANGIÇ: {baslangic_lok['name']}</b>",
        tooltip=baslangic_lok['name'],
        icon=folium.Icon(color='red', icon='home', prefix='fa')
    ).add_to(harita)
    
    # Diğer noktalar
    for sira, sehir_idx in enumerate(tur[1:], start=1):
        lok = lokasyonlar[sehir_idx]
        folium.Marker(
            location=[lok['lat'], lok['lng']],
            popup=f"<b>Sıra {sira}:</b> {lok['name']}",
            tooltip=f"{sira}. {lok['name']}",
            icon=folium.Icon(
                color=renkler[sira % len(renkler)],
                icon='info-sign',
                prefix='glyphicon'
            )
        ).add_to(harita)
    
    # Rota çizgileri
    rota_koordinatlari = []
    for sehir_idx in tur:
        lok = lokasyonlar[sehir_idx]
        rota_koordinatlari.append([lok['lat'], lok['lng']])
    
    # Başlangıca dön
    rota_koordinatlari.append([lokasyonlar[tur[0]]['lat'], lokasyonlar[tur[0]]['lng']])
    
    # Rota çizgisi
    folium.PolyLine(
        rota_koordinatlari,
        color='blue',
        weight=4,
        opacity=0.7,
        tooltip='Optimum Rota'
    ).add_to(harita)
    
    # Animasyon
    plugins.AntPath(
        rota_koordinatlari,
        color='blue',
        weight=3,
        opacity=0.6,
        delay=800
    ).add_to(harita)
    
    return harita


def yakinlasma_grafigi_ciz(iterasyon_mesafeleri: List[float]) -> plt.Figure:
    """ACO yakınsama grafiği"""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    iterasyonlar = range(1, len(iterasyon_mesafeleri) + 1)
    
    ax.plot(iterasyonlar, iterasyon_mesafeleri, 'b-', linewidth=2, marker='o', 
            markersize=4, markevery=max(1, len(iterasyonlar)//20))
    
    ax.set_xlabel('İterasyon Sayısı', fontsize=12, fontweight='bold')
    ax.set_ylabel('En İyi Mesafe (km)', fontsize=12, fontweight='bold')
    ax.set_title('ACO Algoritması Yakınsama Grafiği', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # Son değer
    son_mesafe = iterasyon_mesafeleri[-1]
    ax.axhline(y=son_mesafe, color='r', linestyle='--', alpha=0.5,
               label=f'Minimum: {son_mesafe:.2f} km')
    
    ax.legend(loc='upper right', fontsize=10)
    ax.set_ylim([min(iterasyon_mesafeleri) * 0.95, max(iterasyon_mesafeleri) * 1.05])
    
    plt.tight_layout()
    return fig


def rota_ozet_tablosu_olustur(lokasyonlar: List[Dict], tur: List[int], 
                                mesafe_matrisi: np.ndarray) -> str:
    """Rota özet tablosu HTML"""
    html = """
    <style>
    .route-table {
        width: 100%;
        border-collapse: collapse;
        margin: 20px 0;
        font-size: 14px;
        box-shadow: 0 0 20px rgba(0, 0, 0, 0.15);
    }
    .route-table thead tr {
        background-color: #009879;
        color: #ffffff;
        text-align: left;
    }
    .route-table th,
    .route-table td {
        padding: 12px 15px;
    }
    .route-table tbody tr {
        border-bottom: 1px solid #dddddd;
    }
    .route-table tbody tr:nth-of-type(even) {
        background-color: #f3f3f3;
    }
    .route-table tbody tr:last-of-type {
        border-bottom: 2px solid #009879;
    }
    .route-table tbody tr.total-row {
        font-weight: bold;
        background-color: #009879;
        color: #ffffff;
    }
    </style>
    
    <table class="route-table">
        <thead>
            <tr>
                <th>Sıra</th>
                <th>Lokasyon</th>
                <th>Mesafe (km)</th>
            </tr>
        </thead>
        <tbody>
    """
    
    toplam_mesafe = 0.0
    
    for idx in range(len(tur)):
        mevcut_sehir = tur[idx]
        sonraki_sehir = tur[(idx + 1) % len(tur)]
        
        mesafe = mesafe_matrisi[mevcut_sehir][sonraki_sehir]
        toplam_mesafe += mesafe
        
        if idx == 0:
            sira = "Başlangıç"
        else:
            sira = str(idx)
        
        html += f"""
            <tr>
                <td>{sira}</td>
                <td>{lokasyonlar[mevcut_sehir]['name']}</td>
                <td>{mesafe:.2f}</td>
            </tr>
        """
    
    html += f"""
            <tr class="total-row">
                <td colspan="2">TOPLAM MESAFE</td>
                <td>{toplam_mesafe:.2f} km</td>
            </tr>
        </tbody>
    </table>
    """
    
    return html


def algoritma_bilgisi_goster():
    """ACO algoritması bilgileri"""
    st.markdown("""
    ### 🐜 Karınca Kolonisi Optimizasyonu (ACO)
    
    Doğadaki karıncaların feromon bazlı iletişiminden esinlenmiş optimizasyon algoritması.
    
    #### Parametreler:
    
    - **Alpha (α)**: Feromon etkisi
    - **Beta (β)**: Mesafe etkisi
    - **Rho (ρ)**: Buharlaşma oranı
    - **Karınca Sayısı**: Her iterasyonda çözüm sayısı
    - **İterasyon Sayısı**: Tekrar sayısı
    
    #### Çalışma Prensibi:
    
    1. Her karınca rastgele rota oluşturur
    2. Kısa rotalar daha fazla feromon bırakır
    3. Sonraki karıncalar feromon yoğunluğuna göre karar verir
    4. Zamanla en iyi rota ortaya çıkar
    """)
