from django.urls import path
from .import views
urlpatterns = [
    path('village_tab',views.village, name='village_tab')
]
