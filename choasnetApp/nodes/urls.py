from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_node, name='create'),
    path('node/<int:node_id>/', views.view_node, name='view_node'),
    path('random/', views.random_node, name='random_node'),
]
