from django.shortcuts import render

# Create your views here.
from .models import Book

def home(request):
    books=[
        {'title': 'Laskar Pelangi', 'author': 'Andrea Hirata'},
        {'title': 'Bumi Manusia', 'author': 'Pramoedya Ananta Toer'},
        {'title': 'Negeri 5 Menara', 'author': 'Ahmad Fuadi'}
    ]

    context = {
    'username': 'Mirzam',
    'books': books
    }
    return render(request, 'library/home.html', context)

def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')

        # simpan ke DB
        Book.objects.create(title=title,author=author)

        return render(request, 'library/result.html',{
            'title': title,
            'author': author
        })
    
    return render(request, 'library/add_book.html')

def book_list(request):
    books =  Book.objects.all()
    return render(request,'library/book_list.html', {'books': books})