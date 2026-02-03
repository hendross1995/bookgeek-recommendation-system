"""
Script para poblar la base de datos con libros y ratings
"""
import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from books.models import Book, Rating

# Datos de ejemplo de libros populares
BOOKS_DATA = [
    {"book_id": "isbn:978-0061120084", "title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960, "genres": "Fiction,Classic,Legal Drama"},
    {"book_id": "isbn:978-0451524935", "title": "1984", "author": "George Orwell", "year": 1949, "genres": "Fiction,Dystopian,Science Fiction"},
    {"book_id": "isbn:978-0743273565", "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925, "genres": "Fiction,Classic,Romance"},
    {"book_id": "isbn:978-0618260300", "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937, "genres": "Fantasy,Adventure,Classic"},
    {"book_id": "isbn:978-0316769488", "title": "The Catcher in the Rye", "author": "J.D. Salinger", "year": 1951, "genres": "Fiction,Classic,Coming-of-Age"},
    {"book_id": "isbn:978-0060935467", "title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960, "genres": "Fiction,Classic,Legal Drama"},
    {"book_id": "isbn:978-0141439518", "title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813, "genres": "Romance,Classic,Fiction"},
    {"book_id": "isbn:978-0062315007", "title": "The Alchemist", "author": "Paulo Coelho", "year": 1988, "genres": "Fiction,Philosophy,Adventure"},
    {"book_id": "isbn:978-0439139595", "title": "Harry Potter and the Goblet of Fire", "author": "J.K. Rowling", "year": 2000, "genres": "Fantasy,Young Adult,Magic"},
    {"book_id": "isbn:978-0544003415", "title": "The Lord of the Rings", "author": "J.R.R. Tolkien", "year": 1954, "genres": "Fantasy,Adventure,Epic"},
    {"book_id": "isbn:978-0140283334", "title": "The Odyssey", "author": "Homer", "year": -800, "genres": "Classic,Epic,Mythology"},
    {"book_id": "isbn:978-0143039433", "title": "The Kite Runner", "author": "Khaled Hosseini", "year": 2003, "genres": "Fiction,Drama,Historical"},
    {"book_id": "isbn:978-0142437247", "title": "The Fault in Our Stars", "author": "John Green", "year": 2012, "genres": "Young Adult,Romance,Drama"},
    {"book_id": "isbn:978-0061122415", "title": "The Lovely Bones", "author": "Alice Sebold", "year": 2002, "genres": "Fiction,Mystery,Drama"},
    {"book_id": "isbn:978-0316015844", "title": "Twilight", "author": "Stephenie Meyer", "year": 2005, "genres": "Romance,Fantasy,Young Adult"},
    {"book_id": "isbn:978-0452284234", "title": "Animal Farm", "author": "George Orwell", "year": 1945, "genres": "Fiction,Political,Satire"},
    {"book_id": "isbn:978-0142437261", "title": "The Book Thief", "author": "Markus Zusak", "year": 2005, "genres": "Historical,Fiction,War"},
    {"book_id": "isbn:978-0061122416", "title": "Brave New World", "author": "Aldous Huxley", "year": 1932, "genres": "Science Fiction,Dystopian,Classic"},
    {"book_id": "isbn:978-0316769174", "title": "One Hundred Years of Solitude", "author": "Gabriel García Márquez", "year": 1967, "genres": "Fiction,Magic Realism,Classic"},
    {"book_id": "isbn:978-0060850524", "title": "The Chronicles of Narnia", "author": "C.S. Lewis", "year": 1950, "genres": "Fantasy,Children,Adventure"},
    {"book_id": "isbn:978-0385333849", "title": "The Da Vinci Code", "author": "Dan Brown", "year": 2003, "genres": "Mystery,Thriller,Fiction"},
    {"book_id": "isbn:978-0142424179", "title": "The Giver", "author": "Lois Lowry", "year": 1993, "genres": "Young Adult,Dystopian,Science Fiction"},
    {"book_id": "isbn:978-0345803481", "title": "Fifty Shades of Grey", "author": "E.L. James", "year": 2011, "genres": "Romance,Erotica,Fiction"},
    {"book_id": "isbn:978-0439023481", "title": "The Hunger Games", "author": "Suzanne Collins", "year": 2008, "genres": "Young Adult,Dystopian,Action"},
    {"book_id": "isbn:978-0316346627", "title": "Little Women", "author": "Louisa May Alcott", "year": 1868, "genres": "Classic,Fiction,Family"},
    {"book_id": "isbn:978-0553803716", "title": "A Game of Thrones", "author": "George R.R. Martin", "year": 1996, "genres": "Fantasy,Epic,Adventure"},
    {"book_id": "isbn:978-0307594006", "title": "Gone Girl", "author": "Gillian Flynn", "year": 2012, "genres": "Mystery,Thriller,Psychological"},
    {"book_id": "isbn:978-0142402511", "title": "The Secret Garden", "author": "Frances Hodgson Burnett", "year": 1911, "genres": "Children,Classic,Fiction"},
    {"book_id": "isbn:978-0060256654", "title": "Where the Wild Things Are", "author": "Maurice Sendak", "year": 1963, "genres": "Children,Picture Book,Fantasy"},
    {"book_id": "isbn:978-0316013697", "title": "The Perks of Being a Wallflower", "author": "Stephen Chbosky", "year": 1999, "genres": "Young Adult,Fiction,Coming-of-Age"},
]

def populate_books():
    """Crear libros en la base de datos"""
    print("📚 Poblando libros...")
    created = 0
    
    for book_data in BOOKS_DATA:
        book, created_flag = Book.objects.get_or_create(
            book_id=book_data['book_id'],
            defaults=book_data
        )
        if created_flag:
            created += 1
            print(f"  ✓ {book.title}")
    
    print(f"\n✅ {created} libros nuevos creados, {len(BOOKS_DATA)-created} ya existían")
    return Book.objects.count()

def populate_ratings(num_users=50, ratings_per_user=10):
    """Crear ratings sintéticos"""
    print(f"\n⭐ Generando {num_users * ratings_per_user} ratings...")
    
    books = list(Book.objects.all())
    if not books:
        print("❌ No hay libros en la base de datos")
        return
    
    created = 0
    for user_id in range(1, num_users + 1):
        # Cada usuario califica libros aleatorios
        user_books = random.sample(books, min(ratings_per_user, len(books)))
        
        for book in user_books:
            # Rating entre 1.0 y 5.0, con sesgo hacia valores altos
            rating_value = round(random.triangular(1.0, 5.0, 4.5), 1)
            
            rating, created_flag = Rating.objects.get_or_create(
                user_id=user_id,
                book=book,
                defaults={'rating': rating_value}
            )
            if created_flag:
                created += 1
        
        if user_id % 10 == 0:
            print(f"  Usuarios procesados: {user_id}/{num_users}")
    
    print(f"\n✅ {created} ratings creados")
    return Rating.objects.count()

if __name__ == '__main__':
    print("="*60)
    print("    BOOKGEEK - Poblador de Base de Datos")
    print("="*60)
    
    total_books = populate_books()
    total_ratings = populate_ratings(num_users=100, ratings_per_user=15)
    
    print("\n" + "="*60)
    print(f"📊 RESUMEN FINAL:")
    print(f"   Total de libros: {total_books}")
    print(f"   Total de ratings: {total_ratings}")
    print(f"   Promedio ratings por libro: {total_ratings/total_books:.1f}")
    print("="*60)
    print("\n🚀 ¡Base de datos lista!")
    print("   Ejecuta: python manage.py runserver")
    print("   Visita: http://127.0.0.1:8000")
