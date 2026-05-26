from django.urls import path
from . import views

app_name = 'qrgenerator'

urlpatterns = [
    path('', views.index, name='index'),
    path('generate/', views.generate_qr, name='generate_qr'),
]
