from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    # Web Views
    path('', views.index, name='index'),
    path('book/<str:book_id>/', views.book_detail, name='detail'),
    
    # API Endpoints
    path('api/popular/', views.api_popular, name='api_popular'),
    path('api/collaborative/<int:user_id>/', views.api_collaborative, name='api_collaborative'),
    path('api/content/<str:book_id>/', views.api_content_based, name='api_content'),
    path('api/rate/', views.api_rate_book, name='api_rate'),
]
