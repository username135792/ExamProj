from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Book, Author, Genre

def home(request):
    """Home page with navigation"""
    return render(request, 'ExamApp/home.html')

def book_list(request):
    """Complete list of all books with pagination"""
    books = Book.objects.all()
    paginator = Paginator(books, 10)  # Show 10 books per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'ExamApp/book_list.html', {'page_obj': page_obj})

def books_by_genre(request, genre_id):
    """List of books by specific genre with pagination"""
    genre = get_object_or_404(Genre, id=genre_id)
    books = Book.objects.filter(genre=genre)
    paginator = Paginator(books, 10)  # Show 10 books per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'ExamApp/books_by_genre.html', {
        'genre': genre,
        'page_obj': page_obj
    })

def genre_list(request):
    """List of all genres"""
    genres = Genre.objects.all()
    return render(request, 'ExamApp/genre_list.html', {'genres': genres})

def author_list(request):
    """Complete list of all authors with pagination"""
    authors = Author.objects.all()
    paginator = Paginator(authors, 10)  # Show 10 authors per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'ExamApp/author_list.html', {'page_obj': page_obj})

def author_detail(request, author_id):
    """Individual author page with their books and pagination"""
    author = get_object_or_404(Author, id=author_id)
    books = Book.objects.filter(author=author)
    paginator = Paginator(books, 10)  # Show 10 books per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'ExamApp/author_detail.html', {
        'author': author,
        'page_obj': page_obj
    })
