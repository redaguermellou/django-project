from django.urls import path
from . import views

urlpatterns = [
    path('', views.UserListView.as_view({'get': 'list', 'post': 'create'}), name='user-list'),
]