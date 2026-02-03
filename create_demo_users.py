"""
Script para crear 3 usuarios con perfiles claros y diferentes
para demostrar las recomendaciones personalizadas
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from books.models import Book, Rating

def clear_ratings():
    """Limpiar ratings existentes"""
    Rating.objects.all().delete()
    print("🗑️  Ratings anteriores eliminados\n")

def create_user_profiles():
    """Crear 3 usuarios con gustos diferentes"""
    
    # Usuario 1: Ana - Fan de Fantasía y Aventura
    print("👤 USUARIO 1: ANA - FAN DE FANTASÍA Y AVENTURA")
    print("-" * 60)
    ana_books = [
        ("isbn:978-0439139595", 5.0, "Harry Potter"),  # Harry Potter
        ("isbn:978-0544003415", 5.0, "Lord of the Rings"),  # LOTR
        ("isbn:978-0618260300", 5.0, "The Hobbit"),  # Hobbit
        ("isbn:978-0553803716", 4.5, "Game of Thrones"),  # GoT
        ("isbn:978-0060850524", 4.5, "Chronicles of Narnia"),  # Narnia
        ("isbn:978-0062315007", 4.0, "The Alchemist"),  # Alchemist
        ("isbn:978-0140283334", 3.5, "The Odyssey"),  # Odyssey
    ]
    
    for book_id, rating, title in ana_books:
        try:
            book = Book.objects.get(book_id=book_id)
            Rating.objects.create(user_id=1, book=book, rating=rating)
            print(f"   ⭐ {rating:.1f} - {title}")
        except Book.DoesNotExist:
            print(f"   ❌ No encontrado: {title}")
    
    print("\n✅ Perfil de Ana: Le ENCANTA la fantasía, aventuras épicas y magia\n")
    
    # Usuario 2: Carlos - Fan de Ciencia Ficción y Distopías
    print("👤 USUARIO 2: CARLOS - FAN DE CIENCIA FICCIÓN Y DISTOPÍAS")
    print("-" * 60)
    carlos_books = [
        ("isbn:978-0451524935", 5.0, "1984"),  # 1984
        ("isbn:978-0061122416", 5.0, "Brave New World"),  # Brave New World
        ("isbn:978-0439023481", 4.5, "The Hunger Games"),  # Hunger Games
        ("isbn:978-0142424179", 4.5, "The Giver"),  # The Giver
        ("isbn:978-0452284234", 4.0, "Animal Farm"),  # Animal Farm
        ("isbn:978-0316769174", 3.5, "100 Years of Solitude"),  # 100 Years
        ("isbn:978-0142437261", 3.5, "The Book Thief"),  # Book Thief
    ]
    
    for book_id, rating, title in carlos_books:
        try:
            book = Book.objects.get(book_id=book_id)
            Rating.objects.create(user_id=2, book=book, rating=rating)
            print(f"   ⭐ {rating:.1f} - {title}")
        except Book.DoesNotExist:
            print(f"   ❌ No encontrado: {title}")
    
    print("\n✅ Perfil de Carlos: Le FASCINA la ciencia ficción distópica y crítica social\n")
    
    # Usuario 3: María - Fan de Romance y Drama Contemporáneo
    print("👤 USUARIO 3: MARÍA - FAN DE ROMANCE Y DRAMA")
    print("-" * 60)
    maria_books = [
        ("isbn:978-0141439518", 5.0, "Pride and Prejudice"),  # Pride & Prejudice
        ("isbn:978-0142437247", 5.0, "The Fault in Our Stars"),  # TFIOS
        ("isbn:978-0743273565", 4.5, "The Great Gatsby"),  # Gatsby
        ("isbn:978-0316015844", 4.5, "Twilight"),  # Twilight
        ("isbn:978-0345803481", 4.0, "Fifty Shades"),  # 50 Shades
        ("isbn:978-0316346627", 4.0, "Little Women"),  # Little Women
        ("isbn:978-0316013697", 3.5, "Perks of Being a Wallflower"),  # Perks
        ("isbn:978-0307594006", 3.5, "Gone Girl"),  # Gone Girl
    ]
    
    for book_id, rating, title in maria_books:
        try:
            book = Book.objects.get(book_id=book_id)
            Rating.objects.create(user_id=3, book=book, rating=rating)
            print(f"   ⭐ {rating:.1f} - {title}")
        except Book.DoesNotExist:
            print(f"   ❌ No encontrado: {title}")
    
    print("\n✅ Perfil de María: Le ENCANTA el romance, drama emocional y relaciones\n")

def add_random_users():
    """Esta función ya no crea usuarios adicionales - solo 3 usuarios principales"""
    print("👥 SISTEMA CONFIGURADO PARA 3 USUARIOS ÚNICAMENTE")
    print("-" * 60)
    print("✅ Solo existen los usuarios 1, 2 y 3 con perfiles definidos\n")

def show_summary():
    """Mostrar resumen"""
    total_ratings = Rating.objects.count()
    total_books = Book.objects.count()
    
    print("=" * 60)
    print("📊 RESUMEN DE USUARIOS DEMO")
    print("=" * 60)
    print(f"Total de libros: {total_books}")
    print(f"Total de ratings: {total_ratings}")
    print("\n✅ USUARIOS DEL SISTEMA (ÚNICAMENTE 3):")
    print("  • Usuario 1 (Ana): Fantasía y Aventura 🧙‍♀️")
    print("  • Usuario 2 (Carlos): Ciencia Ficción y Distopías 🚀")
    print("  • Usuario 3 (María): Romance y Drama 💕")
    print("\n⚠️  No hay más usuarios - El sistema trabaja solo con estos 3")
    print("=" * 60)
    print("\n🎯 CÓMO PROBAR LAS RECOMENDACIONES:")
    print("   1. Ejecuta: python manage.py runserver")
    print("   2. Abre: http://localhost:8000")
    print("   3. En el campo 'User ID' prueba: 1, 2 o 3")
    print("   4. Haz clic en 'Mis Recomendaciones'")
    print("\n📱 O PRUEBA LA API:")
    print("   http://localhost:8000/api/collaborative/1/")
    print("   http://localhost:8000/api/collaborative/2/")
    print("   http://localhost:8000/api/collaborative/3/")
    print("=" * 60)

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("    BOOKGEEK - CREADOR DE USUARIOS DEMO")
    print("=" * 60 + "\n")
    
    # Limpiar ratings anteriores
    clear_ratings()
    
    # Crear los 3 usuarios principales
    create_user_profiles()
    
    # Agregar usuarios adicionales
    add_random_users()
    
    # Mostrar resumen
    show_summary()
    
    print("\n💡 SIGUIENTE PASO:")
    print("   Calcula las similaridades para collaborative filtering:")
    print("   python manage.py shell")
    print("   >>> from books.recommender import BookRecommender")
    print("   >>> recommender = BookRecommender()")
    print("   >>> recommender.calculate_similarities()")
    print("   >>> exit()")
    print("\n")
