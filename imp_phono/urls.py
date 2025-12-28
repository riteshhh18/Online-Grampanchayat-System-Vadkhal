from django.urls import path
from . import views
urlpatterns = [
    path('imp_phono_tab',views.imp_phono_tab,name='imp_phono_tab')
]
