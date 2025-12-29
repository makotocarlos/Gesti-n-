from django.urls import path
from .views import login_view, current_user_view, logout_view

urlpatterns = [
    path('login/', login_view, name='login'),
    path('user/', current_user_view, name='current_user'),
    path('logout/', logout_view, name='logout'),
]
