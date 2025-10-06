
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from .models import Book, Author, Feedback
from .forms import FeedbackForm


def library_view(request):
    q = request.GET.get('q') if request.GET.get('q') else ''
    books = Book.objects.filter(title__icontains=q) | Book.objects.filter(author__name__icontains=q)
    authors = Author.objects.all()
    return render(request, "library/home.html", {"books": books, "authors": authors, "q": q})

def book_list(request):
    books = Book.objects.all()
    return render(request, 'library/book_list.html', {'books': books})

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Реєстрація успішна!")
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "library/register.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Ви увійшли в систему!")
            return redirect("home")
    else:
        form = AuthenticationForm()
    return render(request, "library/login.html", {"form": form})

def logout_view(request):
    logout(request)
    messages.info(request, "Ви вийшли з системи.")
    return redirect("home")

def feedback_view(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            messages.success(request, "Дякуємо за відгук!")
            return redirect("feedback")
    else:
        form = FeedbackForm()
    feedbacks = Feedback.objects.all()
    return render(request, "library/feedback.html", {"form": form, "feedbacks": feedbacks})

def about_view(request):
    return render(request, 'library/about.html')


