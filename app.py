# Isparta Aşı Rota Planlama Optimizasyonu
# Ant Colony Optimization ile TSP Çözümü

import streamlit as st
import pandas as pd
from streamlit_folium import folium_static

from google_maps import GoogleMapsService, get_isparta_villages
from aco import AntColonyOptimizer
from visualization import harita_olustur, yakinlasma_grafigi_ciz


st.set_page_config(page_title='Rota Optimizasyonu', layout='wide')


def main():
    st.title('Karınca Kolonisi Algoritması ile Yol Optimizasyonu - Isparta Aşı Dağıtımı')
    st.write('Isparta il merkezinden çıkıp 15 köyde çocuklara aşı yapmak için en kısa rotayı bulun.')
    
    # API Key
    try:
        api_key = st.secrets['GOOGLE_MAPS_API_KEY']
        if api_key == 'YOUR_API_KEY_HERE':
            st.error('Google Maps API Key ekleyin')
            st.stop()
    except:
        st.error('API Key bulunamadı')
        st.stop()
    
    # Parametreler
    st.sidebar.header('Parametreler')
    st.sidebar.header('Parametreler')
    alpha = st.sidebar.slider('Alpha', 0.1, 5.0, 1.0)
    beta = st.sidebar.slider('Beta', 0.1, 10.0, 2.0)
    rho = st.sidebar.slider('Rho', 0.01, 0.99, 0.5)
    n_ants = st.sidebar.slider('Karınca Sayısı', 5, 50, 20)
    n_iterations = st.sidebar.slider('İterasyon', 10, 200, 100)
    
    # Lokasyonlar
    st.subheader('Aşı Noktaları (Köyler)')
    villages = get_isparta_villages()
    st.dataframe(pd.DataFrame(villages), use_container_width=True)
    st.write(f'Toplam: {len(villages)} nokta')
    
    # Başlat
    if st.button('Algoritmayı Başlat'):
        progress = st.progress(0)
        status = st.empty()
        
        try:
            status.text('Koordinatlar alınıyor...')
            progress.progress(20)
            gmaps_service = GoogleMapsService(api_key)
            
            locations = []
            for village in villages:
                try:
                    lat, lng = gmaps_service.get_coordinates(village['address'])
                    locations.append({'name': village['name'], 'address': village['address'], 'lat': lat, 'lng': lng})
                except:
                    pass
            
            status.text('Mesafeler hesaplanıyor...')
            progress.progress(40)
            distance_matrix_km = gmaps_service.get_distance_matrix_km(locations)
            
            status.text('ACO çalışıyor...')
            progress.progress(60)
            aco = AntColonyOptimizer(distance_matrix=distance_matrix_km, n_ants=n_ants, n_iterations=n_iterations, alpha=alpha, beta=beta, rho=rho)
            best_tour, best_distance, iteration_distances = aco.optimize()
            
            progress.progress(100)
            status.empty()
            progress.empty()
            
            st.success('Tamamlandı!')
            
            st.subheader('Sonuçlar')
            col1, col2 = st.columns(2)
            with col1:
                st.metric('Toplam Mesafe', f'{best_distance:.2f} km')
            with col2:
                st.metric('Nokta Sayısı', len(locations))
            
            st.subheader('Yakınsama Grafiği')
            fig = yakinlasma_grafigi_ciz(iteration_distances)
            st.pyplot(fig)
            
            st.subheader('Rota Detayları')
            route_data = []
            for idx in range(len(best_tour)):
                current = best_tour[idx]
                next_city = best_tour[(idx + 1) % len(best_tour)]
                distance = distance_matrix_km[current][next_city]
                route_data.append({'Sıra': idx + 1 if idx > 0 else 'Başlangıç', 'Lokasyon': locations[current]['name'], 'Mesafe (km)': f'{distance:.2f}'})
            
            st.dataframe(pd.DataFrame(route_data), use_container_width=True)
            st.success(f'Toplam: {best_distance:.2f} km')
            
            st.subheader('Harita')
            route_map = harita_olustur(locations, best_tour)
            folium_static(route_map, width=1000, height=500)
            
        except Exception as e:
            st.error(f'Hata: {e}')


if __name__ == '__main__':
    main()

