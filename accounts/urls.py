from django.urls import path
from django.contrib.auth import views as auth_views
from .views import signup, dashboard, home, user_logout,profile

urlpatterns = [
    path('', home, name='home'),

    path('signup/', signup, name='signup'),

    path('login/', auth_views.LoginView.as_view(
        template_name='login.html',
        redirect_authenticated_user=True
    ), name='login'),

    path('logout/', user_logout, name='logout'),

    path('dashboard/', dashboard, name='dashboard'),
    path('profile/', profile, name='profile'),
]