from django.urls import path
from . import views



urlpatterns = [
    path('', views.main_index, name='main_index'),
    path('singularis-admin/login/', views.admin_login, name='admin_login'),
    path('singularis-admin/logout/', views.admin_logout, name='admin_logout'),
    path('singularis-admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('singularis-about-page/',views.about_page,name='about_page'),

    #------------------------------Course------------------------------------------#

    path('singularis-admin/courses/', views.view_courses, name='view_courses'),
    path('singularis-admin/course/add/', views.add_course, name='add_course'),
    path('singularis-admin/course/edit/<int:course_id>/', views.edit_course, name='edit_course'),
    path('singularis-admin/course/delete/<int:course_id>/', views.delete_course, name='delete_course'),

]
