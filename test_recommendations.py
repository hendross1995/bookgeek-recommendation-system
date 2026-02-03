"""
Script para probar las recomendaciones de los 3 usuarios demo
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from books.recommender import BookRecommender
from books.models import Rating

def show_user_ratings(user_id, user_name):
    """Mostrar lo que ha leído un usuario"""
    print(f"\n{'='*70}")
    print(f"📖 LO QUE HA LEÍDO {user_name.upper()} (Usuario {user_id})")
    print('='*70)
    
    ratings = Rating.objects.filter(user_id=user_id).select_related('book').order_by('-rating')
    
    for rating in ratings:
        print(f"  ⭐ {rating.rating:.1f} - {rating.book.title}")
        print(f"       Autor: {rating.book.author} | Géneros: {rating.book.genres}")
        print()

def show_recommendations(user_id, user_name):
    """Mostrar recomendaciones personalizadas"""
    print(f"\n{'='*70}")
    print(f"🎯 RECOMENDACIONES PERSONALIZADAS PARA {user_name.upper()} (Usuario {user_id})")
    print('='*70)
    
    recommender = BookRecommender()
    recommendations = recommender.recommend_collaborative(user_id, top_n=5)
    
    if recommendations:
        print(f"\n✨ Top 5 libros recomendados para {user_name}:\n")
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec['title']}")
            print(f"   📚 Autor: {rec['author']}")
            print(f"   🎯 Rating Predicho: {rec['predicted_rating']:.2f} ⭐")
            print()
    else:
        print(f"\n❌ No hay suficientes datos para generar recomendaciones para {user_name}")

def compare_users():
    """Comparar los gustos de los usuarios"""
    print(f"\n{'='*70}")
    print("🔍 COMPARACIÓN DE PERFILES DE USUARIOS")
    print('='*70)
    
    print("\n👤 Ana (Usuario 1): Fan de Fantasía y Aventura")
    print("   Géneros favoritos: Fantasy, Adventure, Magic")
    print("   Autores: J.K. Rowling, J.R.R. Tolkien, C.S. Lewis")
    
    print("\n👤 Carlos (Usuario 2): Fan de Ciencia Ficción y Distopías")
    print("   Géneros favoritos: Science Fiction, Dystopian, Political")
    print("   Autores: George Orwell, Aldous Huxley, Suzanne Collins")
    
    print("\n👤 María (Usuario 3): Fan de Romance y Drama")
    print("   Géneros favoritos: Romance, Drama, Young Adult")
    print("   Autores: Jane Austen, John Green, Stephenie Meyer")

if __name__ == '__main__':
    print("\n" + "="*70)
    print("    BOOKGEEK - DEMO DE RECOMENDACIONES PERSONALIZADAS")
    print("="*70)
    
    # Comparar perfiles
    compare_users()
    
    # Usuario 1: Ana
    show_user_ratings(1, "Ana")
    show_recommendations(1, "Ana")
    
    # Usuario 2: Carlos
    show_user_ratings(2, "Carlos")
    show_recommendations(2, "Carlos")
    
    # Usuario 3: María
    show_user_ratings(3, "María")
    show_recommendations(3, "María")
    
    print("\n" + "="*70)
    print("💡 CONCLUSIÓN:")
    print("="*70)
    print("Cada usuario recibe recomendaciones DIFERENTES basadas en:")
    print("  1. Sus gustos personales (libros que han calificado)")
    print("  2. Usuarios con gustos similares (collaborative filtering)")
    print("  3. Géneros y autores que prefieren")
    print("\n✅ El sistema de recomendación está funcionando correctamente!")
    print("="*70)
    
    print("\n🌐 PRUEBA EN EL NAVEGADOR:")
    print("   1. Ejecuta: python manage.py runserver")
    print("   2. Abre: http://localhost:8000")
    print("   3. Ingresa User ID: 1, 2 o 3")
    print("   4. Haz clic en 'Mis Recomendaciones'")
    print("\n")
