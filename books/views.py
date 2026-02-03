from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Book, Rating, Similarity
from .recommender import BookRecommender
import json


def index(request):
    """Página principal"""
    recommender = BookRecommender()
    popular_books = recommender.get_popular_books(top_n=12, min_ratings=1)
    return render(request, 'books/index.html', {'popular_books': popular_books})


def book_detail(request, book_id):
    """Detalle de un libro"""
    try:
        book = Book.objects.get(book_id=book_id)
        recommender = BookRecommender()
        similar_books = recommender.recommend_content_based(book_id, top_n=6)
        return render(request, 'books/detail.html', {'book': book, 'similar_books': similar_books})
    except Book.DoesNotExist:
        return render(request, 'books/404.html', status=404)


def api_popular(request):
    """API: Libros populares"""
    top_n = int(request.GET.get('top_n', 10))
    recommender = BookRecommender()
    popular = recommender.get_popular_books(top_n=top_n)
    return JsonResponse({'books': popular}, safe=False)


def api_collaborative(request, user_id):
    """API: Recomendaciones colaborativas"""
    # Validar que solo se usen los usuarios 1, 2 o 3
    if user_id not in [1, 2, 3]:
        return JsonResponse({
            'error': f'Usuario {user_id} no existe',
            'message': 'Solo existen 3 usuarios en el sistema: 1 (Ana), 2 (Carlos), 3 (María)'
        }, status=400)
    
    top_n = int(request.GET.get('top_n', 10))
    recommender = BookRecommender()
    recommendations = recommender.recommend_collaborative(user_id, top_n=top_n)
    return JsonResponse({'books': recommendations}, safe=False)


def api_content_based(request, book_id):
    """API: Libros similares"""
    top_n = int(request.GET.get('top_n', 10))
    recommender = BookRecommender()
    similar = recommender.recommend_content_based(book_id, top_n=top_n)
    return JsonResponse({'books': similar}, safe=False)


@csrf_exempt
def api_rate_book(request):
    """API: Calificar libro"""
    if request.method == 'POST':
        data = json.loads(request.body)
        user_id = data.get('user_id')
        book_id = data.get('book_id')
        rating = float(data.get('rating'))
        
        try:
            book = Book.objects.get(book_id=book_id)
            rating_obj, created = Rating.objects.update_or_create(
                user_id=user_id, book=book, defaults={'rating': rating}
            )
            return JsonResponse({'success': True, 'rating': rating})
        except Book.DoesNotExist:
            return JsonResponse({'error': 'Libro no encontrado'}, status=404)
    return JsonResponse({'error': 'Método no permitido'}, status=405)
