from django.urls import path
from . import views

app_name = 'score'

urlpatterns = [
    path('', views.score_list, name='list'),
    path('add/', views.score_add, name='add'),
    path('edit/<int:score_id>/', views.score_edit, name='edit'),
    path('delete/<int:score_id>/', views.score_delete, name='delete'),
]