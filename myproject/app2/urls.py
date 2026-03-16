from django.urls import path
from . import views

urlpatterns = [
    path('', views.wikipedia_search, name='wikipedia_search'),
]
