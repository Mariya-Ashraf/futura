from django.urls import path
from . import views

urlpatterns = [
    path('',views.function1,name='blue'),
    path('first',views.function2,name='red'),
    path('form',views.add_form,name='fun'),
]