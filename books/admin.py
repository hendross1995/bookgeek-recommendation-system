from django.contrib import admin
from .models import Book, Rating, Similarity


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('book_id', 'title', 'author', 'year', 'genres')
    list_filter = ('year',)
    search_fields = ('title', 'author', 'book_id')
    ordering = ('title',)


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'book', 'rating', 'created')
    list_filter = ('rating', 'created')
    search_fields = ('user_id', 'book__title')
    ordering = ('-created',)


@admin.register(Similarity)
class SimilarityAdmin(admin.ModelAdmin):
    list_display = ('source', 'target', 'similarity')
    list_filter = ('similarity',)
    search_fields = ('source', 'target')
    ordering = ('-similarity',)

