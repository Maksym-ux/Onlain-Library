from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Comment, Feedback, Book

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['user','book','text']

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['user','subject', 'message']

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title','description','author','cover_image']


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
