from django.contrib import admin
from django.urls import path
from portfolio_project.views import home_view
from django_distill import distill_path

def get_index():
    return None 

urlpatterns = [
    path('admin/', admin.site.urls),
    distill_path('', home_view, name='home', distill_func=get_index),
]