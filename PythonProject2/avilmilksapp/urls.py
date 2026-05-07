from django.urls import path
from . import views
urlpatterns = [
    path('',views.function1,name='avil'),
    path('first',views.function2,name='milk'),
]