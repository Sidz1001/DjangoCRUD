from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('addstudent/', views.create_student, name='addstudent'),
    path('admindashboard/', views.admin_dashboard, name='admindashboard'),
    path('edit/<int:id>/', views.edit_student, name='edit_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
]