from django.urls import path
from . import views

urlpatterns = [
    path('' , views.home),
    path('add/',views.add_students),
    path('student/<int:id>',views.student_detail),
    path('edit/<int:id>',views.edit_student),
    path('delete/<int:id>',views.delete_student)
]