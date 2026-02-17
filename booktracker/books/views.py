from django.shortcuts import render, redirect
from .models import Book


def home(request):
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        total_pages = request.POST.get('total_pages')
        current_page = request.POST.get('current_page')
        summary = request.POST.get('summary')
        reminder_date = request.POST.get('reminder_date')
        image = request.FILES.get('image')

        Book.objects.create(
            title=title,
            author=author,
            total_pages=total_pages,
            current_page=current_page,
            summary=summary,
            reminder_date=reminder_date,
            image=image
        )

        return redirect('home')

    books = Book.objects.all()
    return render(request, 'books/home.html', {'books': books})


def update_page(request, id):
    book = Book.objects.get(id=id)

    if request.method == "POST":
        new_page = request.POST.get('current_page')
        book.current_page = new_page
        book.save()
        return redirect('home')

    return render(request, 'books/update.html', {'book': book})


def delete_book(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('home')
