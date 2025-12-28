from django.urls import path
from .import views

urlpatterns = [
    path('',views.home,name="home"),
    path('documents_tab',views.documents_tab,name="documents_tab")
]
