from django.urls import path
from . import views
urlpatterns = [
    # Public
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects_view, name='projects'),
    path('services/', views.services, name='services'),
path('certificates/', views.certificates, name='certificates'),
    path('contact/', views.contact, name='contact'),

    path('api/projects/', views.projects_api, name='projects_api'),
    path('contact/submit/', views.contact_submit, name='contact_submit'),

    # Admin Panel
    path('admin-panel/', views.admin_login, name='admin_login'),
    path('admin-panel/logout/', views.admin_logout, name='admin_logout'),
    path('admin-panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/settings/', views.admin_settings, name='admin_settings'),

    path('admin-panel/projects/', views.admin_projects, name='admin_projects'),
    path('admin-panel/projects/add/', views.admin_project_add, name='admin_project_add'),
    path('admin-panel/projects/<int:pk>/edit/', views.admin_project_edit, name='admin_project_edit'),
    path('admin-panel/projects/<int:pk>/delete/', views.admin_project_delete, name='admin_project_delete'),

    path('admin-panel/messages/', views.admin_messages, name='admin_messages'),
    path('admin-panel/messages/<int:pk>/', views.admin_message_view, name='admin_message_view'),
    path('admin-panel/messages/<int:pk>/delete/', views.admin_message_delete, name='admin_message_delete'),

    path('admin-panel/certificates/', views.admin_certificates, name='admin_certificates'),
    path('admin-panel/certificates/add/', views.admin_certificate_add, name='admin_certificate_add'),
    path('admin-panel/certificates/<int:pk>/edit/', views.admin_certificate_edit, name='admin_certificate_edit'),
    path('admin-panel/certificates/<int:pk>/delete/', views.admin_certificate_delete, name='admin_certificate_delete'),

    path('admin-panel/skills/', views.admin_skills, name='admin_skills'),
    path('admin-panel/skills/add/', views.admin_skill_add, name='admin_skill_add'),
    path('admin-panel/skills/<int:pk>/edit/', views.admin_skill_edit, name='admin_skill_edit'),
    path('admin-panel/skills/<int:pk>/delete/', views.admin_skill_delete, name='admin_skill_delete'),
]