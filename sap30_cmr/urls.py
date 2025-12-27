from django.contrib import admin
from django.urls import path, include
from apps.users import views as user_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', user_views.user_list, name='user-list'),
    path('users/create/', user_views.user_create, name='user-create'),
    path('projects/', include('apps.projects.urls')),
    path('tasks/', include('apps.tasks.urls')),
]