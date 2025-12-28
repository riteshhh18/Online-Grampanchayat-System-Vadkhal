from django.urls import path
from .import views
urlpatterns = [
    path('members_tab',views.members, name='members_tab')
]
