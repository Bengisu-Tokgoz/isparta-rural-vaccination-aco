"""
Ant Colony Optimization (ACO) Algoritması
Travelling Salesman Problem (TSP) çözümü için
"""

import numpy as np
from typing import List, Tuple
import random


class AntColonyOptimizer:
    """
    Karınca Kolonisi Optimizasyonu ile TSP çözücü sınıf
    """
    
    def __init__(
        self,
        distance_matrix: np.ndarray,
        n_ants: int = 20,
        n_iterations: int = 100,
        alpha: float = 1.0,
        beta: float = 2.0,
        rho: float = 0.5,
        q: float = 100.0
    ):
        """
        ACO başlatıcı
        
        Args:
            distance_matrix: NxN mesafe matrisi
            n_ants: Karınca sayısı
            n_iterations: İterasyon sayısı
            alpha: Feromon önem katsayısı (τ^α)
            beta: Mesafe önem katsayısı (η^β) 
            rho: Feromon buharlaşma oranı (0-1 arası)
            q: Feromon yoğunluğu sabiti
        """
        self.distance_matrix = distance_matrix
        self.n_cities = len(distance_matrix)
        self.n_ants = n_ants
        self.n_iterations = n_iterations
        self.alpha = alpha
        self.beta = beta
        self.rho = rho
        self.q = q
        
        # Feromon matrisini başlat (başlangıçta tüm kenarlar eşit feromon)
        self.pheromone_matrix = np.ones((self.n_cities, self.n_cities))
        
        # Görünürlük matrisi (heuristic) - mesafenin tersi
        # Sıfır mesafeleri önlemek için epsilon ekle
        self.visibility_matrix = np.zeros((self.n_cities, self.n_cities))
        for i in range(self.n_cities):
            for j in range(self.n_cities):
                if i != j and self.distance_matrix[i][j] > 0:
                    self.visibility_matrix[i][j] = 1.0 / self.distance_matrix[i][j]
        
        # En iyi çözümü sakla
        self.best_tour = None
        self.best_distance = float('inf')
        self.iteration_best_distances = []
    
    def _calculate_tour_distance(self, tour: List[int]) -> float:
        """
        Bir turun toplam mesafesini hesaplar
        
        Args:
            tour: Şehir indekslerinin sırası
            
        Returns:
            Toplam mesafe
        """
        distance = 0.0
        for i in range(len(tour) - 1):
            distance += self.distance_matrix[tour[i]][tour[i + 1]]
        # Başlangıç noktasına dön
        distance += self.distance_matrix[tour[-1]][tour[0]]
        return distance
    
    def _select_next_city(self, current_city: int, unvisited_cities: List[int]) -> int:
        """
        Olasılık dağılımına göre bir sonraki şehri seçer
        
        Args:
            current_city: Mevcut şehir indeksi
            unvisited_cities: Ziyaret edilmemiş şehir indeksleri
            
        Returns:
            Seçilen şehir indeksi
        """
        # Olasılık hesaplama: P_ij = (τ_ij^α * η_ij^β) / Σ(τ_ik^α * η_ik^β)
        probabilities = [] 
        
        for city in unvisited_cities:
            pheromone = self.pheromone_matrix[current_city][city] ** self.alpha
            visibility = self.visibility_matrix[current_city][city] ** self.beta
            probabilities.append(pheromone * visibility)
        
        # Normalize et
        total = sum(probabilities)
        if total == 0:
            # Eğer tüm olasılıklar sıfırsa rastgele seç
            return random.choice(unvisited_cities)
        
        probabilities = [p / total for p in probabilities]
        
        # Olasılıklara göre seçim yap
        selected_city = np.random.choice(unvisited_cities, p=probabilities)
        return selected_city
    
    def _construct_solution(self) -> List[int]:
        """
        Bir karınca için çözüm oluşturur (bir tur)
        
        Returns:
            Şehir sıralaması (tur)
        """
        # Başlangıç şehrini seç (genelde 0 - depo/merkez)
        tour = [0]
        unvisited = list(range(1, self.n_cities))
        
        current_city = 0
        
        # Tüm şehirler ziyaret edilene kadar devam et
        while unvisited:
            next_city = self._select_next_city(current_city, unvisited)
            tour.append(next_city)
            unvisited.remove(next_city)
            current_city = next_city
        
        return tour
    
    def _update_pheromones(self, all_tours: List[List[int]], all_distances: List[float]):
        """
        Feromon matrisini günceller
        
        Args:
            all_tours: Tüm karıncaların turları
            all_distances: Tüm turların mesafeleri
        """
        # Buharlaşma
        self.pheromone_matrix *= (1 - self.rho)
        
        # Her karınca feromon bırakır
        for tour, distance in zip(all_tours, all_distances):
            # Δτ = Q / L (L: tur mesafesi)
            pheromone_deposit = self.q / distance
            
            # Tur boyunca feromon bırak
            for i in range(len(tour) - 1):
                self.pheromone_matrix[tour[i]][tour[i + 1]] += pheromone_deposit
                self.pheromone_matrix[tour[i + 1]][tour[i]] += pheromone_deposit
            
            # Başlangıca dönüş
            self.pheromone_matrix[tour[-1]][tour[0]] += pheromone_deposit
            self.pheromone_matrix[tour[0]][tour[-1]] += pheromone_deposit
    
    def optimize(self) -> Tuple[List[int], float, List[float]]:
        """
        ACO algoritmasını çalıştırır
        
        Returns:
            (en_iyi_tur, en_iyi_mesafe, iterasyon_mesafeleri)
        """
        self.iteration_best_distances = []
        
        for iteration in range(self.n_iterations):
            # Tüm karıncalar için çözüm oluştur
            all_tours = []
            all_distances = []
            
            for ant in range(self.n_ants):
                tour = self._construct_solution()
                distance = self._calculate_tour_distance(tour)
                
                all_tours.append(tour)
                all_distances.append(distance)
                
                # En iyi çözümü güncelle
                if distance < self.best_distance:
                    self.best_distance = distance
                    self.best_tour = tour.copy()
            
            # Feromonları güncelle
            self._update_pheromones(all_tours, all_distances)
            
            # Bu iterasyondaki en iyi mesafeyi kaydet
            iteration_best = min(all_distances)
            self.iteration_best_distances.append(self.best_distance)
            
            # İlerleme mesajı (her 10 iterasyonda bir)
            if (iteration + 1) % 10 == 0:
                print(f"İterasyon {iteration + 1}/{self.n_iterations} - "
                      f"En iyi mesafe: {self.best_distance:.2f} km")
        
        return self.best_tour, self.best_distance, self.iteration_best_distances


def format_tour_with_names(tour: List[int], location_names: List[str]) -> List[str]:
    """
    Tur indekslerini lokasyon isimleriyle formatlar
    
    Args:
        tour: Şehir indeksleri
        location_names: Lokasyon isimleri
        
    Returns:
        İsimlerle formatlanmış tur
    """
    return [location_names[i] for i in tour]
