from django.contrib import admin  
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),  
    path('', views.home, name="home"),
    path('register/', views.register, name="register"),
    path('credential/', views.credential, name="credential"),
    path('login/', views.voter_login, name="login"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('vote/', views.vote, name="vote"),
    path('result/', views.result, name="result"),
]