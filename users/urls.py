from django.urls import path
from django.contrib.auth import views as auth_views
from . import views as users_views

urlpatterns = [
    path("register/", users_views.register, name="register"),

    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),

    # FIXED LOGOUT
    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="homepage"),
        name="logout"
    ),
]