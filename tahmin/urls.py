from django.urls import path
from . import views

app_name = 'tahmin'

urlpatterns = [
    path('', views.index, name='index'),
]
