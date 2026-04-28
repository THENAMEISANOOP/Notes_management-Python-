from django.urls import path
from . import views

urlpatterns = [
    #web
    path('dashboard/', views.dashboard_notes, name='dashboard'),
    path('create/', views.note_create, name='note_create'),
    path('update/<int:pk>/', views.note_update, name='note_update'),
    path('delete/<int:pk>/', views.note_delete, name='note_delete'),


     # API
    path('api/notes/', views.api_notes, name='api_notes'),
    path('api/notes/<int:pk>/', views.api_note_detail, name='api_note_detail'),
]