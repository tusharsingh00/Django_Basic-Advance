from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('delete/<int:id>/', views.delete_todo, name='delete_todo'),
    path('toggle/<int:id>/', views.toggle_status, name='toggle_status'),
    # path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
]