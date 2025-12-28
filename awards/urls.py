from django.urls import path
from . import views
urlpatterns = [
    path('awards_tab/', views.awards_tab, name='awards_tab')
]
