from django.urls import path 
from . import views

app_name = 'todo'
urlpatterns = [
    path('',views.todo_all, name = "list" ),
    path('new_post/', views.todo_view, name="new_post"),
    path('edit/<int:pk>/', views.edit_todo, name = "edit"),
    path('delete/<int:pk>/', views.delete_todo, name="delete")
]
