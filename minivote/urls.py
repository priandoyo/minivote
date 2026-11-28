from django.contrib import admin
from django.urls import path

from polls import views


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.home, name="home"),

    path("register/", views.register, name="register"),

    path("login/", views.login_view, name="login"),

    path("logout/", views.logout_view, name="logout"),

    path("candidate/add/", views.add_candidate, name="add_candidate"),

    path("vote/", views.cast_vote, name="vote"),
]
