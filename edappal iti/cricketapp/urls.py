from django.urls import path
from . import views

urlpatterns = [
    path('', views.function1, name='cricketapp'),
    path('Student', views.function2, name='student'),
    path('College', views.function3, name='college'),
    path('school', views.function4, name='school'),
    path('student/<int:id>', views.student_edit, name='edit'),
    path('delete/<int:id>', views.student_delete, name='delete'),
]
