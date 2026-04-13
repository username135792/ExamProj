from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('books/', views.book_list, name='book_list'),
    path('genres/', views.genre_list, name='genre_list'),
    path('genres/<int:genre_id>/', views.books_by_genre, name='books_by_genre'),
    path('authors/', views.author_list, name='author_list'),
    path('authors/<int:author_id>/', views.author_detail, name='author_detail'),
]