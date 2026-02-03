"""
Sistema de Recomendación de Libros
Implementa 3 algoritmos basados en MovieGEEK
"""
import numpy as np
import pandas as pd
from django.db.models import Count, Avg, Q
from sklearn.metrics.pairwise import cosine_similarity
from .models import Book, Rating, Similarity


class BookRecommender:
    
    # ==================== ALGORITMO 1: POPULARITY ====================
    def get_popular_books(self, top_n=10, min_ratings=1):
        """
        Libros más populares basados en número de ratings y promedio
        (min_ratings=1 para funcionar con solo 3 usuarios)
        """
        popular = Rating.objects.values('book_id', 'book__title', 'book__author') \
            .annotate(
                count=Count('id'),
                avg_rating=Avg('rating')
            ) \
            .filter(count__gte=min_ratings) \
            .order_by('-count', '-avg_rating')[:top_n]
        
        return list(popular)
    
    
    # ==================== ALGORITMO 2: COLLABORATIVE FILTERING ====================
    def calculate_similarities(self):
        """
        Calcula similaridades item-item basadas en ratings de usuarios
        Mismo algoritmo que item_similarity_calculator.py de MovieGEEK
        """
        print("📊 Construyendo matriz de ratings...")
        
        # Crear matriz user-item
        ratings_data = Rating.objects.all().values('user_id', 'book_id', 'rating')
        df = pd.DataFrame(list(ratings_data))
        
        if df.empty:
            print("❌ No hay ratings en la base de datos")
            return
        
        # Pivot: filas=usuarios, columnas=libros, valores=ratings
        ratings_matrix = df.pivot_table(
            index='user_id',
            columns='book_id',
            values='rating'
        ).fillna(0)
        
        print(f"Matriz: {ratings_matrix.shape[0]} usuarios x {ratings_matrix.shape[1]} libros")
        
        # Calcular similaridad coseno entre libros (columnas)
        print("🧮 Calculando similaridades coseno...")
        similarities = cosine_similarity(ratings_matrix.T)  # Transponer para item-item
        
        # Guardar en base de datos
        print("💾 Guardando similaridades...")
        Similarity.objects.all().delete()  # Limpiar anteriores
        
        book_ids = ratings_matrix.columns.tolist()
        similarities_to_save = []
        
        for i, source_id in enumerate(book_ids):
            for j, target_id in enumerate(book_ids):
                if i != j and similarities[i][j] > 0.1:  # Solo guardar si sim > 0.1
                    similarities_to_save.append(
                        Similarity(
                            source=source_id,
                            target=target_id,
                            similarity=float(similarities[i][j])
                        )
                    )
        
        # Bulk create para eficiencia
        Similarity.objects.bulk_create(similarities_to_save, batch_size=1000)
        print(f"✅ {len(similarities_to_save)} similaridades guardadas")
    
    
    def predict_rating_collaborative(self, user_id, book_id, k=10):
        """
        Predice rating usando collaborative filtering
        Formula: r̂(u,i) = r̄(u) + Σ(sim(i,j) * (r(u,j) - r̄(u))) / Σ|sim(i,j)|
        """
        # Obtener ratings del usuario
        user_ratings = Rating.objects.filter(user_id=user_id).values('book_id', 'rating')
        if not user_ratings:
            return None
        
        user_ratings_dict = {r['book_id']: r['rating'] for r in user_ratings}
        user_mean = np.mean(list(user_ratings_dict.values()))
        
        # Obtener libros similares que el usuario ha calificado
        similar_books = Similarity.objects.filter(
            source=book_id,
            target__in=user_ratings_dict.keys()
        ).order_by('-similarity')[:k]
        
        if not similar_books:
            return user_mean
        
        # Calcular predicción ponderada
        numerator = 0
        denominator = 0
        
        for sim in similar_books:
            sim_value = sim.similarity
            rating = user_ratings_dict[sim.target]
            numerator += sim_value * (rating - user_mean)
            denominator += abs(sim_value)
        
        if denominator == 0:
            return user_mean
        
        predicted_rating = user_mean + (numerator / denominator)
        
        # Clip entre 1 y 5
        return max(1.0, min(5.0, predicted_rating))
    
    
    def recommend_collaborative(self, user_id, top_n=10, k=10):
        """
        Recomienda libros usando collaborative filtering
        """
        # Obtener libros que el usuario NO ha leído
        user_books = set(Rating.objects.filter(user_id=user_id).values_list('book_id', flat=True))
        all_books = Book.objects.exclude(book_id__in=user_books).values_list('book_id', flat=True)
        
        # Predecir rating para cada libro
        predictions = []
        for book_id in all_books:
            predicted_rating = self.predict_rating_collaborative(user_id, book_id, k)
            if predicted_rating:
                predictions.append({
                    'book_id': book_id,
                    'predicted_rating': predicted_rating
                })
        
        # Ordenar por rating predicho
        predictions.sort(key=lambda x: x['predicted_rating'], reverse=True)
        
        # Obtener detalles de los top N
        top_book_ids = [p['book_id'] for p in predictions[:top_n]]
        books = Book.objects.filter(book_id__in=top_book_ids)
        
        result = []
        for book in books:
            pred = next(p for p in predictions if p['book_id'] == book.book_id)
            result.append({
                'book_id': book.book_id,
                'title': book.title,
                'author': book.author,
                'predicted_rating': pred['predicted_rating'],
                'cover_url': book.cover_url
            })
        
        return result
    
    
    # ==================== ALGORITMO 3: CONTENT-BASED ====================
    def recommend_content_based(self, book_id, top_n=10):
        """
        Recomienda libros similares basados en géneros (Jaccard similarity)
        Más simple que LDA pero efectivo
        """
        try:
            source_book = Book.objects.get(book_id=book_id)
        except Book.DoesNotExist:
            return []
        
        source_genres = set(source_book.genres.split(',')) if source_book.genres else set()
        source_author = source_book.author
        
        if not source_genres:
            return []
        
        # Obtener todos los libros excepto el actual
        all_books = Book.objects.exclude(book_id=book_id)
        
        similarities = []
        for book in all_books:
            target_genres = set(book.genres.split(',')) if book.genres else set()
            
            if not target_genres:
                continue
            
            # Jaccard similarity para géneros
            intersection = len(source_genres & target_genres)
            union = len(source_genres | target_genres)
            genre_sim = intersection / union if union > 0 else 0
            
            # Bonus si es del mismo autor
            author_bonus = 0.3 if book.author == source_author else 0
            
            total_sim = genre_sim + author_bonus
            
            if total_sim > 0.1:
                similarities.append({
                    'book_id': book.book_id,
                    'title': book.title,
                    'author': book.author,
                    'similarity': total_sim,
                    'cover_url': book.cover_url
                })
        
        # Ordenar por similaridad
        similarities.sort(key=lambda x: x['similarity'], reverse=True)
        
        return similarities[:top_n]
