from django.urls import path
from .views import student_list,add_student,update_student,delete_student

urlpatterns = [
    path('api/students/',student_list),
    path('api/students/add/',add_student),
    path('api/students/update/<int:id>/',update_student),
    path('api/students/delete/<int:id>/',delete_student),
]