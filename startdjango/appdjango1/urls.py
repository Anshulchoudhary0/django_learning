from django.contrib import admin
from django.urls import path 
from . import views 


urlpatterns = [
    path('', views.index, name='blank'),
    path('admin/', admin.site.urls),
    path('home/', views.home, name='home'),
    path('about/', views.about , name='about'),
    path('contact/', views.contact , name='contact'),
]
