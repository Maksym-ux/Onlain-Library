from django.urls import path
from . import views


urlpatterns = [
    path("", views.library_view, name="home"),
    path('book_list/', views.book_list, name='book_list'),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("feedback/", views.feedback_view, name="feedback"),
    path("about/", views.about_view,name="about"),

]
